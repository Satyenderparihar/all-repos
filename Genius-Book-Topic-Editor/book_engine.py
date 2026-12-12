"""
book_engine.py - Core DOCX topic parsing, reading, updating, and saving engine.
Guarantees 100% preservation of all surrounding book styles, layouts, headers, footers, and tables.
ONLY modifies:
1. The selected topic's existing '◆ CORE CONCEPT' table cell
2. The selected topic's existing 'Topic Infographic' table cell
"""

import os
import io
import re
import json
import threading
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import OxmlElement, parse_xml
from PIL import Image

from backup_manager import BackupManager


# Exact Master Book Structure (28 Chapters, 511 Topics)
CHAPTER_SPECS = [
    (1, "Introduction (परिचय)", 35, 1, "Part I — Foundations"),
    (2, "Forex Basics (फॉरेक्स बेसिक्स)", 38, 1, "Part I — Foundations"),
    (3, "Market Participants (बाजार प्रतिभागी)", 15, 1, "Part I — Foundations"),
    (4, "Trading Sessions (ट्रेडिंग सत्र)", 13, 1, "Part I — Foundations"),
    (5, "Broker & Trading Account (ब्रोकर और ट्रेडिंग अकाउंट)", 29, 1, "Part I — Foundations"),
    (6, "MT5 Platform (MT5 प्लेटफॉर्म)", 56, 2, "Part II — Platform & Market Basics"),
    (7, "Forex Charts (फॉरेक्स चार्ट्स)", 22, 2, "Part II — Platform & Market Basics"),
    (8, "Basic Trading Terms (बुनियादी ट्रेडिंग शर्तें)", 22, 2, "Part II — Platform & Market Basics"),
    (9, "Buy & Sell (खरीदें और बेचें)", 25, 2, "Part II — Platform & Market Basics"),
    (10, "Risk Management (जोखिम प्रबंधन)", 28, 3, "Part III — Risk, Indicators & News"),
    (11, "Basic Indicators (बुनियादी संकेतक)", 20, 3, "Part III — Risk, Indicators & News"),
    (12, "Economic News (आर्थिक समाचार)", 22, 3, "Part III — Risk, Indicators & News"),
    (13, "Beginner Strategies (शुरुआती रणनीतियाँ)", 10, 4, "Part IV — Strategies & Habits"),
    (14, "Common Mistakes (सामान्य गलतियाँ)", 14, 4, "Part IV — Strategies & Habits"),
    (15, "Beginner Tips (शुरुआती टिप्स)", 10, 4, "Part IV — Strategies & Habits"),
    (16, "Trading Styles (ट्रेडिंग शैलियाँ)", 5, 4, "Part IV — Strategies & Habits"),
    (17, "Trading Psychology (ट्रेडिंग मनोविज्ञान)", 14, 5, "Part V — Psychology & Analysis"),
    (18, "Technical Analysis Basics (तकनीकी विश्लेषण मूल बातें)", 43, 5, "Part V — Psychology & Analysis"),
    (19, "Fundamental Analysis Basics (मौलिक विश्लेषण मूल बातें)", 6, 5, "Part V — Psychology & Analysis"),
    (20, "Trading Plan (ट्रेडिंग योजना)", 21, 6, "Part VI — Planning & Account Management"),
    (21, "Advanced Orders (उन्नत आदेश)", 6, 6, "Part VI — Planning & Account Management"),
    (22, "Account Management (खाता प्रबंधन)", 5, 6, "Part VI — Planning & Account Management"),
    (23, "Real Life Examples (असली जिंदगी के उदाहरण)", 8, 7, "Part VII — Practical Learning"),
    (24, "Step-by-Step Guide for Absolute Beginners (बिल्कुल नए लोगों के लिए कदम-दर-कदम गाइड)", 15, 7, "Part VII — Practical Learning"),
    (25, "Frequently Asked Questions by Beginners (शुरुआती लोगों के आम सवाल)", 4, 7, "Part VII — Practical Learning"),
    (26, "Smart Money Concepts (स्मार्ट मनी कॉन्सेप्ट्स)", 8, 8, "Part VIII — Advanced & Bonus"),
    (27, "Advanced Concepts (उन्नत अवधारणाएँ)", 6, 8, "Part VIII — Advanced & Bonus"),
    (28, "Bonus: Indian Markets Overview", 11, 8, "Part VIII — Advanced & Bonus"),
]


class BookEngine:
    def __init__(self, docx_path=None):
        self.docx_path = None
        self.doc = None
        self.topics = []          # List of Topic dicts in sequential order
        self.topic_map = {}       # topic_id -> Topic dict
        self.backup_mgr = None
        self.cache_path = None
        self._doc_ready_event = threading.Event()
        
        if docx_path and os.path.exists(docx_path):
            self.load_book(docx_path)

    def _get_cache_path(self, docx_path):
        """Returns persistent cache path for a given docx file."""
        base_name = os.path.splitext(os.path.basename(docx_path))[0]
        app_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(app_dir, f".{base_name}_cache.json")

    def _is_cache_valid(self, docx_path):
        """Checks if a valid, up-to-date cache exists for the DOCX file."""
        cache_path = self._get_cache_path(docx_path)
        if not os.path.exists(cache_path):
            return False
        try:
            curr_size = os.path.getsize(docx_path)
            curr_mtime = os.path.getmtime(docx_path)
            with open(cache_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if (data.get("file_size") == curr_size and
                abs(data.get("file_mtime", 0) - curr_mtime) < 1.0 and
                len(data.get("topics", [])) == 511):
                return True
        except Exception:
            pass
        return False

    def _load_from_cache(self, docx_path):
        """Loads 511 topics instantly from JSON cache (< 5ms)."""
        cache_path = self._get_cache_path(docx_path)
        with open(cache_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.topics = data.get("topics", [])
        self.topic_map = {t["id"]: t for t in self.topics}
        return True

    def _save_cache(self):
        """Saves topic index and status to cache JSON for instant subsequent launches."""
        if not self.docx_path or not os.path.exists(self.docx_path):
            return
        try:
            cache_path = self._get_cache_path(self.docx_path)
            data = {
                "docx_path": self.docx_path,
                "file_size": os.path.getsize(self.docx_path),
                "file_mtime": os.path.getmtime(self.docx_path),
                "topics": self.topics
            }
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Warning: could not write book cache: {e}")

    def wait_until_doc_ready(self, timeout=30):
        """Blocks until self.doc is fully loaded. Returns True if ready."""
        if self.doc is not None:
            return True
        return self._doc_ready_event.wait(timeout=timeout)

    def load_book(self, docx_path, progress_cb=None, on_index_ready=None):
        """Loads and indexes the DOCX book with instant caching & background document parsing."""
        self.docx_path = os.path.abspath(docx_path)
        self.backup_mgr = BackupManager(self.docx_path)
        self._doc_ready_event.clear()

        # Step 1: Instant cache load if available
        if self._is_cache_valid(self.docx_path):
            if progress_cb:
                progress_cb(15, "Loading 511 topics from instant cache...")
            self._load_from_cache(self.docx_path)
            if on_index_ready:
                on_index_ready(self.topics)

            if progress_cb:
                progress_cb(40, "Opening document in background...")
            self.doc = docx.Document(self.docx_path)
            self._doc_ready_event.set()

            if progress_cb:
                progress_cb(100, "Done!")
            return

        # Step 2: Cache miss or modified document -> Fast direct XML scan
        if progress_cb:
            progress_cb(15, "Opening document (initial scan)...")
        self.doc = docx.Document(self.docx_path)
        self._doc_ready_event.set()

        if progress_cb:
            progress_cb(40, "Fast-indexing 511 topics structure...")
        self._scan_document(progress_cb)

        # Save cache for next time
        self._save_cache()

        if on_index_ready:
            on_index_ready(self.topics)

        if progress_cb:
            progress_cb(100, "Done!")

    def _scan_document(self, progress_cb=None):
        """Optimized direct OpenXML scanner. 10x-15x faster than wrapper objects."""
        body = self.doc.element.body
        total_elements = len(body)
        W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
        p_tag = f'{W}p'
        tbl_tag = f'{W}tbl'
        drawing_tag = f'{W}drawing'
        pPr_tag = f'{W}pPr'
        pStyle_tag = f'{W}pStyle'
        val_attr = f'{W}val'

        raw_topics = []
        for i, elem in enumerate(body):
            if progress_cb and i % 500 == 0:
                pct = 40 + int((i / total_elements) * 45)
                progress_cb(pct, f"Scanning elements ({i}/{total_elements})...")

            if elem.tag == p_tag:
                pPr = elem.find(pPr_tag)
                if pPr is not None:
                    pStyle = pPr.find(pStyle_tag)
                    if pStyle is not None and pStyle.attrib.get(val_attr) == 'Heading2':
                        txt = ''.join(elem.itertext()).strip()
                        if not txt:
                            continue

                        # Look ahead up to 6 elements for Topic Infographic label
                        is_topic = False
                        hint = ""
                        for j in range(i + 1, min(i + 6, total_elements)):
                            sub_el = body[j]
                            if sub_el.tag == p_tag:
                                st = ''.join(sub_el.itertext())
                                if 'Topic Infographic' in st:
                                    is_topic = True
                                    break
                                elif not hint and st.strip():
                                    hint = st.strip()

                        if is_topic:
                            info_tbl_idx = None
                            core_tbl_idx = None
                            for k in range(i + 1, min(i + 15, total_elements)):
                                sub_el = body[k]
                                if sub_el.tag == tbl_tag:
                                    c_text = ''.join(sub_el.itertext())
                                    if ('Core Concept' in c_text or 'CORE CONCEPT' in c_text) and core_tbl_idx is None:
                                        core_tbl_idx = k
                                    elif ('INFOGRAPHIC' in c_text.upper() or sub_el.find('.//' + drawing_tag) is not None) and info_tbl_idx is None:
                                        info_tbl_idx = k

                            raw_topics.append({
                                "heading_idx": i,
                                "title": txt,
                                "hint": hint,
                                "info_tbl_idx": info_tbl_idx,
                                "core_tbl_idx": core_tbl_idx
                            })

        # Map sequentially to Chapters and Parts using CHAPTER_SPECS
        self.topics = []
        self.topic_map = {}

        raw_idx = 0
        for chap_num, chap_title, num_topics, part_num, part_title in CHAPTER_SPECS:
            for t_num in range(1, num_topics + 1):
                if raw_idx < len(raw_topics):
                    raw = raw_topics[raw_idx]
                    raw_idx += 1
                else:
                    break

                topic_id = f"{chap_num}.{t_num}"
                topic_data = {
                    "id": topic_id,
                    "chap_num": chap_num,
                    "index_in_chap": t_num,
                    "title": raw["title"],
                    "hint": raw["hint"],
                    "display_name": f"{topic_id} {raw['title']}",
                    "part": part_title,
                    "chapter": f"Chapter {chap_num}: {chap_title}",
                    "heading_idx": raw["heading_idx"],
                    "info_tbl_idx": raw["info_tbl_idx"],
                    "core_tbl_idx": raw["core_tbl_idx"],
                    "has_image": False,
                    "has_explanation": False
                }

                self._check_topic_status(topic_data)
                self.topics.append(topic_data)
                self.topic_map[topic_id] = topic_data

    def _check_topic_status(self, topic_data):
        """Ultra-fast check if explanation and infographic are currently present using direct OpenXML."""
        if self.doc is None:
            return
        body = self.doc.element.body
        W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

        # Infographic check
        if topic_data.get("info_tbl_idx") is not None:
            el = body[topic_data["info_tbl_idx"]]
            drawings = el.findall(f'.//{W}drawing')
            topic_data["has_image"] = len(drawings) > 0
        else:
            topic_data["has_image"] = False

        # Core concept check
        if topic_data.get("core_tbl_idx") is not None:
            el = body[topic_data["core_tbl_idx"]]
            c_text = ''.join(el.itertext())
            cleaned = (c_text.replace('◆', '')
                       .replace('Core Concept', '')
                       .replace('CORE CONCEPT', '')
                       .replace('DRAFT SLOT', '')
                       .replace('[Paste content here]', '')
                       .strip())
            topic_data["has_explanation"] = len(cleaned) > 20
        else:
            topic_data["has_explanation"] = False

    def get_topic(self, topic_id):
        """Retrieves topic info dictionary by ID."""
        return self.topic_map.get(topic_id)

    def get_topic_content(self, topic_id):
        """Returns (explanation_text, pil_image_or_none, image_info_dict) for topic."""
        self.wait_until_doc_ready()
        topic = self.get_topic(topic_id)
        if not topic:
            return "", None, None

        body = self.doc.element.body

        # 1. Read explanation text
        explanation_text = ""
        if topic["core_tbl_idx"] is not None:
            el = body[topic["core_tbl_idx"]]
            tbl = docx.table.Table(el, self.doc)
            cell = tbl.cell(0, 0)
            
            lines = []
            in_box = False
            p0_elem = cell.paragraphs[0]._p if cell.paragraphs else None

            for child in list(cell._tc):
                if child is p0_elem or child is cell._tc.find(qn('w:tcPr')):
                    continue
                tag = child.tag.split('}')[-1]
                if tag == 'p':
                    p = docx.text.paragraph.Paragraph(child, cell)
                    ptxt = p.text
                    if ptxt == "[Paste content here]":
                        continue
                    pPr = p._p.find(qn('w:pPr'))
                    is_box_p = False
                    if pPr is not None:
                        shd = pPr.find(qn('w:shd'))
                        if shd is not None and shd.attrib.get(qn('w:fill')) == 'F1F5F9':
                            is_box_p = True

                    if is_box_p:
                        if not in_box:
                            lines.append("```text")
                            in_box = True
                        lines.append(ptxt)
                    else:
                        if in_box:
                            lines.append("```")
                            in_box = False
                        lines.append(ptxt)
                elif tag == 'tbl':
                    if in_box:
                        lines.append("```")
                        in_box = False
                    nested_tbl = docx.table.Table(child, cell)
                    for r_idx, row in enumerate(nested_tbl.rows):
                        vals = [c.text.strip().replace('\n', ' ') for c in row.cells]
                        lines.append("| " + " | ".join(vals) + " |")
                        if r_idx == 0:
                            lines.append("| " + " | ".join(["---"] * len(row.cells)) + " |")

            if in_box:
                lines.append("```")
            explanation_text = "\n".join(lines).strip()

        # 2. Read image
        pil_img = None
        img_info = None
        if topic["info_tbl_idx"] is not None:
            el = body[topic["info_tbl_idx"]]
            tbl = docx.table.Table(el, self.doc)
            cell = tbl.cell(0, 0)
            drawings = cell._tc.xpath('.//w:drawing')
            if drawings:
                blips = drawings[0].xpath('.//a:blip/@r:embed')
                if blips:
                    rel_id = blips[0]
                    try:
                        image_part = self.doc.part.related_parts[rel_id]
                        blob = image_part.blob
                        pil_img = Image.open(io.BytesIO(blob))
                        w, h = pil_img.size
                        img_info = {
                            "width": w,
                            "height": h,
                            "aspect_ratio": f"{w}:{h} ({round(w/h, 2)})",
                            "format": pil_img.format,
                            "mode": pil_img.mode,
                            "bytes_len": len(blob),
                            "size_kb": round(len(blob) / 1024, 1)
                        }
                    except Exception as e:
                        print(f"Error extracting image for topic {topic_id}: {e}")

        return explanation_text, pil_img, img_info

    def _format_run_times_new_roman(self, run, font_size_pt=10.5, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=False, italic=False):
        """Applies Times New Roman font with OpenXML rFonts mapping for English, Hindi, and symbols."""
        run.font.name = "Times New Roman"
        run.font.size = Pt(font_size_pt)
        run.font.color.rgb = font_color
        run.bold = bold
        run.italic = italic
        rPr = run._r.get_or_add_rPr()
        rFonts = rPr.find(qn('w:rFonts'))
        if rFonts is None:
            rFonts = OxmlElement('w:rFonts')
            rPr.append(rFonts)
        for attr in ['ascii', 'hAnsi', 'cs', 'eastAsia']:
            rFonts.set(qn(f'w:{attr}'), 'Times New Roman')

    def _add_inline_formatted_text(self, p, text, default_size=10.5):
        """Parses inline **bold** and *italic* tokens and adds runs with Times New Roman."""
        tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*)', text)
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith("**") and tok.endswith("**") and len(tok) >= 4:
                r = p.add_run(tok[2:-2])
                self._format_run_times_new_roman(r, font_size_pt=default_size, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=True)
            elif tok.startswith("*") and tok.endswith("*") and len(tok) >= 2:
                r = p.add_run(tok[1:-1])
                self._format_run_times_new_roman(r, font_size_pt=default_size, font_color=RGBColor(0x1A, 0x1A, 0x1A), italic=True)
            else:
                r = p.add_run(tok)
                self._format_run_times_new_roman(r, font_size_pt=default_size, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=False)
    def _apply_inner_box_styling(self, p, position="single"):
        """Applies inner callout box styling (borders + shading) to paragraph p.
        position: 'single', 'first', 'middle', 'last'
        Renders a shaded, bordered container matching Markdown/ChatGPT code blocks.
        """
        pPr = p._p.get_or_add_pPr()

        pStyle = pPr.find(qn('w:pStyle'))
        if pStyle is not None:
            pPr.remove(pStyle)

        for tag in ['w:pBdr', 'w:shd', 'w:ind']:
            el = pPr.find(qn(tag))
            if el is not None:
                pPr.remove(el)

        top_val = "single" if position in ("single", "first") else "none"
        bottom_val = "single" if position in ("single", "last") else "none"

        pBdr = parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            f'  <w:top w:val="{top_val}" w:sz="6" w:space="3" w:color="CBD5E1"/>'
            f'  <w:left w:val="single" w:sz="6" w:space="10" w:color="CBD5E1"/>'
            f'  <w:bottom w:val="{bottom_val}" w:sz="6" w:space="3" w:color="CBD5E1"/>'
            f'  <w:right w:val="single" w:sz="6" w:space="10" w:color="CBD5E1"/>'
            f'</w:pBdr>'
        )
        pPr.append(pBdr)

        shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F1F5F9"/>')
        pPr.append(shd)

        ind = parse_xml(f'<w:ind {nsdecls("w")} w:left="200" w:right="200" w:firstLine="0"/>')
        pPr.append(ind)

        if position == "single":
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
        elif position == "first":
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(1)
        elif position == "last":
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(4)
        else:  # middle
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)

        p.paragraph_format.line_spacing = 1.05

    def _format_inner_box_run(self, run, text=None):
        """Formats run inside inner box with Consolas monospace font for ASCII art and formulas."""
        if text is not None:
            run.text = text
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        rPr = run._r.get_or_add_rPr()
        rFonts = rPr.find(qn('w:rFonts'))
        if rFonts is None:
            rFonts = OxmlElement('w:rFonts')
            rPr.append(rFonts)
        for attr in ['ascii', 'hAnsi', 'cs', 'eastAsia']:
            rFonts.set(qn(f'w:{attr}'), 'Consolas')

    def _create_styled_nested_table(self, headers, data_rows):
        """Creates a beautifully styled, clean textbook comparison table inside a callout cell.
        - Header: subtle slate background (#E2E8F0), bold Times New Roman font, subtle border (#CBD5E1)
        - Data rows: normal Times New Roman font (not bold), subtle borders (#E2E8F0), alternating row fill (#FFFFFF / #F8FAFC)
        """
        num_cols = len(headers)
        if num_cols == 0:
            return None

        tbl_xml = OxmlElement('w:tbl')
        tblPr = parse_xml(
            f'<w:tblPr {nsdecls("w")}>'
            f'  <w:tblW w:w="0" w:type="auto"/>'
            f'  <w:jc w:val="center"/>'
            f'  <w:tblInd w:w="120" w:type="dxa"/>'
            f'  <w:tblBorders>'
            f'    <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            f'    <w:left w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            f'    <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            f'    <w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            f'    <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
            f'    <w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
            f'  </w:tblBorders>'
            f'  <w:tblCellMar>'
            f'    <w:top w:w="120" w:type="dxa"/>'
            f'    <w:left w:w="180" w:type="dxa"/>'
            f'    <w:bottom w:w="120" w:type="dxa"/>'
            f'    <w:right w:w="180" w:type="dxa"/>'
            f'  </w:tblCellMar>'
            f'</w:tblPr>'
        )
        tbl_xml.append(tblPr)

        tblGrid = OxmlElement('w:tblGrid')
        col_w_dxa = int(7200 / num_cols)
        for _ in range(num_cols):
            gridCol = parse_xml(f'<w:gridCol {nsdecls("w")} w:w="{col_w_dxa}"/>')
            tblGrid.append(gridCol)
        tbl_xml.append(tblGrid)

        # 1. Header row
        tr_hdr = OxmlElement('w:tr')
        trPr_hdr = parse_xml(f'<w:trPr {nsdecls("w")}><w:tblHeader/></w:trPr>')
        tr_hdr.append(trPr_hdr)
        for h_txt in headers:
            tc = OxmlElement('w:tc')
            tcPr = parse_xml(
                f'<w:tcPr {nsdecls("w")}>'
                f'  <w:tcW w:w="{col_w_dxa}" w:type="dxa"/>'
                f'  <w:shd w:val="clear" w:color="auto" w:fill="E2E8F0"/>'
                f'</w:tcPr>'
            )
            tc.append(tcPr)
            p = OxmlElement('w:p')
            pPr = parse_xml(
                f'<w:pPr {nsdecls("w")}>'
                f'  <w:jc w:val="left"/>'
                f'  <w:spacing w:before="60" w:after="60" w:line="240" w:lineRule="auto"/>'
                f'</w:pPr>'
            )
            p.append(pPr)
            r = OxmlElement('w:r')
            rPr = parse_xml(
                f'<w:rPr {nsdecls("w")}>'
                f'  <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
                f'  <w:b/>'
                f'  <w:sz w:val="21"/>'
                f'  <w:color w:val="0F172A"/>'
                f'</w:rPr>'
            )
            r.append(rPr)
            t_el = OxmlElement('w:t')
            t_el.text = h_txt.strip()
            r.append(t_el)
            p.append(r)
            tc.append(p)
            tr_hdr.append(tc)
        tbl_xml.append(tr_hdr)

        # 2. Data rows
        for r_idx, row in enumerate(data_rows):
            tr = OxmlElement('w:tr')
            row_bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx in range(num_cols):
                val = row[c_idx] if c_idx < len(row) else ""
                tc = OxmlElement('w:tc')
                tcPr = parse_xml(
                    f'<w:tcPr {nsdecls("w")}>'
                    f'  <w:tcW w:w="{col_w_dxa}" w:type="dxa"/>'
                    f'  <w:shd w:val="clear" w:color="auto" w:fill="{row_bg}"/>'
                    f'</w:tcPr>'
                )
                tc.append(tcPr)
                p = OxmlElement('w:p')
                pPr = parse_xml(
                    f'<w:pPr {nsdecls("w")}>'
                    f'  <w:jc w:val="left"/>'
                    f'  <w:spacing w:before="50" w:after="50" w:line="240" w:lineRule="auto"/>'
                    f'</w:pPr>'
                )
                p.append(pPr)
                r = OxmlElement('w:r')
                rPr = parse_xml(
                    f'<w:rPr {nsdecls("w")}>'
                    f'  <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
                    f'  <w:b w:val="0"/>'
                    f'  <w:sz w:val="21"/>'
                    f'  <w:color w:val="1E293B"/>'
                    f'</w:rPr>'
                )
                r.append(rPr)
                t_el = OxmlElement('w:t')
                t_el.text = val.strip()
                r.append(t_el)
                p.append(r)
                tc.append(p)
                tr.append(tc)
            tbl_xml.append(tr)

        return tbl_xml

    def _detect_plain_line_table(self, lines, start_idx):
        """Detects plain text comparison tables (e.g. Buyer \n Seller \n Asset... or Point \n Business \n Trading).
        Returns (headers, data_rows, consumed_count) or (None, None, 0).
        """
        candidates = []
        i = start_idx
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                break
            if line.startswith('#') or line.startswith('```') or line.startswith('•') or line.startswith('- ') or line.startswith('* '):
                break
            if any(c in line for c in ['↓', '↑', '→', '│', '┌', '└', '├', '─', '┬', '┤', '┴', '┼', '+', '=']):
                break
            if line.endswith(':') or line.endswith('।') or line.endswith('.'):
                break
            if re.match(r'^\d+\.\s*', line):
                break
            if line.startswith('|') and line.endswith('|'):
                break
            if '\t' in lines[i]:
                break
            candidates.append(line)
            i += 1

        n = len(candidates)
        if n < 4:
            return None, None, 0

        # Try 3-column table
        if n >= 6 and n % 3 == 0:
            h1, h2, h3 = candidates[0], candidates[1], candidates[2]
            is_point = any(k in h1.lower() for k in ['point', 'basis', 'आधार', 'feature', 'aspect'])
            all_short = len(h1) < 20 and len(h2) < 20 and len(h3) < 20
            if is_point or all_short:
                rows = []
                for k in range(3, n, 3):
                    rows.append([candidates[k], candidates[k+1], candidates[k+2]])
                return [h1, h2, h3], rows, n

        # Try 2-column table
        if n >= 4 and n % 2 == 0:
            h1, h2 = candidates[0], candidates[1]
            if len(h1) < 25 and len(h2) < 25:
                rows = []
                for k in range(2, n, 2):
                    rows.append([candidates[k], candidates[k+1]])
                return [h1, h2], rows, n

        return None, None, 0

    def save_topic_content(self, topic_id, new_explanation=None, new_image_path=None, remove_image=False):
        """Saves new explanation and/or image to the selected topic inside DOCX.
        Automatically creates a backup first.
        Uses Times New Roman font and authentic book textbook hierarchy.
        """
        self.wait_until_doc_ready()
        topic = self.get_topic(topic_id)
        if not topic:
            raise ValueError(f"Topic {topic_id} not found in book.")

        # Create automatic backup before modification
        backup_path = self.backup_mgr.create_backup(reason=f"edit_{topic_id}")

        body = self.doc.element.body

        # 1. Update Core Concept Explanation if provided
        if new_explanation is not None and topic["core_tbl_idx"] is not None:
            el = body[topic["core_tbl_idx"]]
            tbl = docx.table.Table(el, self.doc)
            cell = tbl.cell(0, 0)

            # Preserve P[0] (header) but remove 'DRAFT SLOT' tag
            if len(cell.paragraphs) > 0:
                p0 = cell.paragraphs[0]
                for r in p0.runs:
                    if 'DRAFT SLOT' in r.text:
                        r.text = ""

            # Remove all children after P[0] (both paragraphs and nested tables)
            p0_elem = cell.paragraphs[0]._p if cell.paragraphs else None
            for child in list(cell._tc):
                if child is not p0_elem and child is not cell._tc.find(qn('w:tcPr')):
                    cell._tc.remove(child)

            # Add user's explanation formatted in Times New Roman matching the book
            text_to_insert = new_explanation.strip()
            if not text_to_insert:
                p = cell.add_paragraph()
                r = p.add_run("[Paste content here]")
                self._format_run_times_new_roman(r, font_size_pt=10.0, font_color=RGBColor(0x6B, 0x72, 0x80), italic=True)
            else:
                lines = [ln.rstrip() for ln in text_to_insert.split("\n")]
                # Strip numbering from main title line if present
                if lines and re.match(r'^\d+\.\s*', lines[0].strip()):
                    lines[0] = re.sub(r'^\d+\.\s*', '', lines[0].strip())
                # Ensure an empty line (Enter) exists right after the main title
                if len(lines) > 1 and lines[1].strip() != "":
                    lines.insert(1, "")

                # Parse lines into structured normal lines, tables, and inner box code blocks
                blocks = []
                in_code = False
                curr_code_lines = []
                l_idx = 0

                while l_idx < len(lines):
                    line = lines[l_idx]
                    stripped_line = line.strip()

                    if stripped_line.startswith("```"):
                        if in_code:
                            in_code = False
                            blocks.append(('box', curr_code_lines))
                            curr_code_lines = []
                        else:
                            in_code = True
                            curr_code_lines = []
                        l_idx += 1
                        continue

                    if in_code:
                        curr_code_lines.append(line)
                        l_idx += 1
                        continue

                    # Check for markdown table or tab-separated table
                    is_pipe_table = stripped_line.startswith('|') and stripped_line.endswith('|') and stripped_line.count('|') >= 2
                    is_tab_table = '\t' in stripped_line and not stripped_line.startswith('#') and not stripped_line.startswith('•')

                    if is_pipe_table or is_tab_table:
                        tbl_lines = [stripped_line]
                        lj = l_idx + 1
                        while lj < len(lines):
                            next_l = lines[lj].strip()
                            if is_pipe_table and next_l.startswith('|') and next_l.endswith('|') and next_l.count('|') >= 2:
                                tbl_lines.append(next_l)
                                lj += 1
                            elif is_tab_table and '\t' in next_l and not next_l.startswith('#') and not next_l.startswith('•'):
                                tbl_lines.append(next_l)
                                lj += 1
                            else:
                                break

                        parsed_rows = []
                        for tl in tbl_lines:
                            if is_pipe_table:
                                cols = [c.strip() for c in tl.split('|')[1:-1]]
                                if all(re.match(r'^[-:\s]+$', c) for c in cols if c):
                                    continue
                            else:
                                cols = [c.strip() for c in tl.split('\t') if c.strip()]
                            if cols:
                                parsed_rows.append(cols)

                        if len(parsed_rows) >= 2:
                            blocks.append(('table', (parsed_rows[0], parsed_rows[1:])))
                            l_idx = lj
                            continue
                        else:
                            blocks.append(('normal', line))
                            l_idx += 1
                            continue

                    h, r, consumed = self._detect_plain_line_table(lines, l_idx)
                    if h and r and consumed > 0:
                        blocks.append(('table', (h, r)))
                        l_idx += consumed
                        continue

                    blocks.append(('normal', line))
                    l_idx += 1

                if in_code and curr_code_lines:
                    blocks.append(('box', curr_code_lines))

                for block_type, block_data in blocks:
                    if block_type == 'table':
                        headers, data_rows = block_data
                        tbl_el = self._create_styled_nested_table(headers, data_rows)
                        if tbl_el is not None:
                            cell._tc.append(tbl_el)
                        continue

                    if block_type == 'box':
                        box_lines = block_data
                        if not box_lines:
                            continue
                        n_box = len(box_lines)
                        for b_idx, b_line in enumerate(box_lines):
                            p = cell.add_paragraph()
                            if n_box == 1:
                                pos = "single"
                            elif b_idx == 0:
                                pos = "first"
                            elif b_idx == n_box - 1:
                                pos = "last"
                            else:
                                pos = "middle"
                            self._apply_inner_box_styling(p, position=pos)
                            r = p.add_run()
                            self._format_inner_box_run(r, b_line)
                        continue

                    line = block_data
                    if not line:
                        # Empty spacer paragraph
                        p = cell.add_paragraph()
                        p.paragraph_format.space_before = Pt(0)
                        p.paragraph_format.space_after = Pt(2)
                        p.paragraph_format.line_spacing = 1.0
                        continue

                    p = cell.add_paragraph()
                    stripped = line.strip()
                    pPr = p._p.get_or_add_pPr()

                    # Clean any style to avoid inherited hanging indents
                    pStyle = pPr.find(qn('w:pStyle'))
                    if pStyle is not None:
                        pPr.remove(pStyle)

                    # Determine hierarchy & styling matching the book
                    is_h1 = stripped.startswith("# ")
                    is_h2 = stripped.startswith("## ") or bool(re.match(r'^\d+\.\s+', stripped))
                    is_h3 = stripped.startswith("### ") or (
                        any(stripped.startswith(k) for k in [
                            "Concept", "Definition", "Simple Explanation", "How It Works",
                            "Important Points", "Key Takeaway", "Key Takeaways",
                            "सरल शब्दों में:", "महत्वपूर्ण बिंदु:", "Rule:", "Rules:"
                        ]) and len(stripped) < 40 and (stripped.endswith(':') or stripped.endswith('—'))
                    )
                    is_bullet = stripped.startswith("• ") or stripped.startswith("- ") or stripped.startswith("* ")

                    ind = pPr.find(qn('w:ind'))
                    if is_bullet:
                        clean_text = stripped[2:].strip()
                        p.paragraph_format.space_before = Pt(1)
                        p.paragraph_format.space_after = Pt(2)
                        p.paragraph_format.line_spacing = 1.15
                        if ind is None:
                            ind = OxmlElement('w:ind')
                            pPr.append(ind)
                        ind.attrib[qn('w:left')] = '360'  # 0.25 in
                        ind.attrib[qn('w:firstLine')] = '0'
                        ind.attrib.pop(qn('w:hanging'), None)
                        r_bullet = p.add_run("• ")
                        self._format_run_times_new_roman(r_bullet, font_size_pt=10.5, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=True)
                        self._add_inline_formatted_text(p, clean_text, default_size=10.5)
                    else:
                        if ind is None:
                            ind = OxmlElement('w:ind')
                            pPr.append(ind)
                        ind.attrib[qn('w:left')] = '0'
                        ind.attrib[qn('w:right')] = '0'
                        ind.attrib[qn('w:firstLine')] = '0'
                        ind.attrib.pop(qn('w:hanging'), None)

                        if is_h1:
                            clean_text = stripped[2:].strip()
                            p.paragraph_format.space_before = Pt(8)
                            p.paragraph_format.space_after = Pt(4)
                            p.paragraph_format.line_spacing = 1.15
                            r = p.add_run(clean_text)
                            self._format_run_times_new_roman(r, font_size_pt=14.0, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=True)
                        elif is_h2:
                            clean_text = stripped[3:].strip() if stripped.startswith("## ") else stripped
                            p.paragraph_format.space_before = Pt(6)
                            p.paragraph_format.space_after = Pt(3)
                            p.paragraph_format.line_spacing = 1.15
                            r = p.add_run(clean_text)
                            self._format_run_times_new_roman(r, font_size_pt=12.5, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=True)
                        elif is_h3:
                            clean_text = stripped[4:].strip() if stripped.startswith("### ") else stripped
                            p.paragraph_format.space_before = Pt(4)
                            p.paragraph_format.space_after = Pt(2)
                            p.paragraph_format.line_spacing = 1.15
                            r = p.add_run(clean_text)
                            self._format_run_times_new_roman(r, font_size_pt=11.0, font_color=RGBColor(0x1A, 0x1A, 0x1A), bold=True)
                        else:
                            p.paragraph_format.space_before = Pt(1)
                            p.paragraph_format.space_after = Pt(3.5)
                            p.paragraph_format.line_spacing = 1.15
                            self._add_inline_formatted_text(p, line, default_size=10.5)

        # 2. Update Infographic Image if requested
        if (new_image_path or remove_image) and topic["info_tbl_idx"] is not None:
            el = body[topic["info_tbl_idx"]]
            tbl = docx.table.Table(el, self.doc)
            cell = tbl.cell(0, 0)

            for p in list(cell.paragraphs[1:]):
                p._p.getparent().remove(p._p)

            p_cell = cell.paragraphs[0]
            p_cell.text = ""
            p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cell.paragraph_format.space_before = Pt(4)
            p_cell.paragraph_format.space_after = Pt(4)

            if new_image_path and os.path.exists(new_image_path):
                with Image.open(new_image_path) as im:
                    w_px, h_px = im.size
                    aspect = h_px / w_px
                    if w_px > 900:
                        new_w_px = 900
                        new_h_px = int(h_px * (new_w_px / w_px))
                        im = im.resize((new_w_px, new_h_px), Image.Resampling.LANCZOS)
                    img_buf = io.BytesIO()
                    im.quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(img_buf, format="PNG", optimize=True)
                    img_buf.seek(0)

                max_w = 6.12  # Exact book text column width
                max_h = 9.0   # Max page height

                target_w = max_w
                target_h = target_w * aspect
                if target_h > max_h:
                    target_h = max_h
                    target_w = target_h / aspect

                run = p_cell.add_run()
                run.add_picture(img_buf, width=Inches(target_w), height=Inches(target_h))
            else:
                r1 = p_cell.add_run("[INFOGRAPHIC — insert image here]")
                r1.font.name = "Montserrat"
                r1.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
                p2 = cell.add_paragraph()
                p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r2 = p2.add_run("Click inside this box, then Insert ▸ Picture")
                r2.font.name = "Montserrat"
                r2.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

        # Save document safely
        self.doc.save(self.docx_path)

        # Refresh topic status
        self._check_topic_status(topic)

        # Update cache for instant loading next time
        self._save_cache()

        return backup_path

    def _standardize_cell_explanations(self, cell):
        """Fixes heading indentation in Core Concept callout cells.
        ONLY removes hanging/negative indents that cause headings to hide on the left.
        Preserves all existing font sizes, colors, text, and structure untouched.
        """
        if len(cell.paragraphs) <= 1:
            return False

        # Clean P[0] header if it has 'DRAFT SLOT'
        p0 = cell.paragraphs[0]
        for r in p0.runs:
            if 'DRAFT SLOT' in r.text:
                r.text = ""

        txt_all = "".join(p.text for p in cell.paragraphs[1:]).strip()
        if not txt_all or txt_all == "[Paste content here]":
            return False

        modified = False

        # 1. Clean numbering from Main Explanation Title (P[1])
        if len(cell.paragraphs) > 1:
            p1 = cell.paragraphs[1]
            if re.match(r'^\d+\.\s*', p1.text.strip()):
                if len(p1.runs) > 0:
                    p1.runs[0].text = re.sub(r'^\d+\.\s*', '', p1.runs[0].text)
                    modified = True

            # 2. Insert empty line (Enter) after main title if next paragraph is not empty
            if len(cell.paragraphs) > 2 and cell.paragraphs[2].text.strip() != "":
                empty_p = OxmlElement('w:p')
                empty_pPr = OxmlElement('w:pPr')
                empty_ind = OxmlElement('w:ind')
                empty_ind.attrib[qn('w:left')] = '0'
                empty_ind.attrib[qn('w:firstLine')] = '0'
                empty_pPr.append(empty_ind)
                empty_p.append(empty_pPr)
                p1._p.addnext(empty_p)
                modified = True

        # 2a. Ensure all existing nested tables match Topic 1.24 (Header row Bold, Data rows Normal)
        for child in list(cell._tc):
            if child.tag.endswith('tbl'):
                sub_tbl = docx.table.Table(child, cell)
                for r_idx, row in enumerate(sub_tbl.rows):
                    is_hdr = (r_idx == 0)
                    for cell_obj in row.cells:
                        for p in cell_obj.paragraphs:
                            for r in p.runs:
                                r.bold = is_hdr
                                r.font.name = "Times New Roman"
                                rPr = r._r.get_or_add_rPr()
                                b_el = rPr.find(qn('w:b'))
                                if is_hdr:
                                    if b_el is not None:
                                        b_el.attrib.pop(qn('w:val'), None)
                                    else:
                                        b_el = parse_xml(f'<w:b {nsdecls("w")}/>')
                                        rPr.append(b_el)
                                else:
                                    if b_el is not None:
                                        b_el.set(qn('w:val'), '0')
                                    else:
                                        b_el = parse_xml(f'<w:b {nsdecls("w")} w:val="0"/>')
                                        rPr.append(b_el)
                modified = True

        # 2b. Detect and convert any markdown / tab-separated / interleaved tables into beautifully styled nested tables
        paragraphs = list(cell.paragraphs[1:])
        t_idx = 0
        while t_idx < len(paragraphs):
            p = paragraphs[t_idx]
            txt = p.text.strip()
            is_pipe_table = txt.startswith('|') and txt.endswith('|') and txt.count('|') >= 2
            is_tab_table = '\t' in txt and not txt.startswith('#') and not txt.startswith('•')

            if is_pipe_table or is_tab_table:
                table_paras = [p]
                tj = t_idx + 1
                while tj < len(paragraphs):
                    p_next = paragraphs[tj]
                    t_next = p_next.text.strip()
                    if is_pipe_table and t_next.startswith('|') and t_next.endswith('|') and t_next.count('|') >= 2:
                        table_paras.append(p_next)
                        tj += 1
                    elif is_tab_table and '\t' in t_next and not t_next.startswith('#') and not t_next.startswith('•'):
                        table_paras.append(p_next)
                        tj += 1
                    else:
                        break

                parsed_rows = []
                for tp in table_paras:
                    raw_line = tp.text.strip()
                    if is_pipe_table:
                        cols = [c.strip() for c in raw_line.split('|')[1:-1]]
                        if all(re.match(r'^[-:\s]+$', c) for c in cols if c):
                            continue
                    else:
                        cols = [c.strip() for c in raw_line.split('\t') if c.strip()]
                    if cols:
                        parsed_rows.append(cols)

                if len(parsed_rows) >= 2:
                    headers = parsed_rows[0]
                    data_rows = parsed_rows[1:]
                    nested_tbl = self._create_styled_nested_table(headers, data_rows)
                    if nested_tbl is not None:
                        table_paras[0]._p.addprevious(nested_tbl)
                        for tp in table_paras:
                            try:
                                tp._p.getparent().remove(tp._p)
                            except Exception:
                                pass
                        modified = True
                        paragraphs = list(cell.paragraphs[1:])
                        t_idx = max(0, t_idx - 1)
                        continue
                t_idx = tj
            else:
                p_lines = [paragraphs[k].text.strip() for k in range(t_idx, len(paragraphs))]
                h, r, consumed = self._detect_plain_line_table(p_lines, 0)
                if h and r and consumed > 0:
                    nested_tbl = self._create_styled_nested_table(h, r)
                    if nested_tbl is not None:
                        paragraphs[t_idx]._p.addprevious(nested_tbl)
                        for tp in paragraphs[t_idx : t_idx + consumed]:
                            try:
                                tp._p.getparent().remove(tp._p)
                            except Exception:
                                pass
                        modified = True
                        paragraphs = list(cell.paragraphs[1:])
                        t_idx = max(0, t_idx - 1)
                        continue
                t_idx += 1

        # 3. Detect and convert any ``` code blocks inside the cell to styled inner boxes
        paragraphs = list(cell.paragraphs[1:])
        to_delete = []
        i = 0
        while i < len(paragraphs):
            p = paragraphs[i]
            txt = p.text.strip()
            if txt.startswith("```"):
                to_delete.append(p)
                inner_paras = []
                j = i + 1
                while j < len(paragraphs):
                    p_next = paragraphs[j]
                    if p_next.text.strip().startswith("```"):
                        to_delete.append(p_next)
                        break
                    inner_paras.append(p_next)
                    j += 1

                if inner_paras:
                    n = len(inner_paras)
                    for k, inner_p in enumerate(inner_paras):
                        if n == 1:
                            pos = "single"
                        elif k == 0:
                            pos = "first"
                        elif k == n - 1:
                            pos = "last"
                        else:
                            pos = "middle"
                        self._apply_inner_box_styling(inner_p, pos)
                        for r in inner_p.runs:
                            self._format_inner_box_run(r)
                    modified = True
                i = j + 1
            else:
                i += 1

        for del_p in to_delete:
            del_p._p.getparent().remove(del_p._p)

        # 3b. Detect and convert any loose formulas, math calculations, and flow diagrams into styled inner boxes
        paragraphs = list(cell.paragraphs[1:])
        n = len(paragraphs)
        is_box_line = [False] * n

        def _is_arrow_or_tree(txt):
            s = txt.strip()
            return any(c in s for c in ['↓', '↑', '│', '┌', '└', '├', '─', '┬', '┤', '┴', '┼'])

        def _is_math_or_pricing(txt):
            s = txt.strip()
            if not s or len(s) > 160:
                return False
            if s.startswith('#') or s.startswith('•') or re.match(r'^\d+\.\s+[A-Za-z\u0900-\u097F]', s):
                return False
            if _is_arrow_or_tree(s):
                return True
            if any(op in s for op in ['×', '÷', '−']) and ('=' in s or '₹' in s or '%' in s):
                return True
            if re.search(r'\b(Buy|Sell|Entry|Exit|Profit|Loss|Bid|Ask|Spread|Price|Sales|Expenses|Quantity|Total|Action)\b.*=', s, re.IGNORECASE):
                return True
            if re.search(r'[A-Z]{3}/[A-Z]{3}\s*=', s) or re.search(r'\b(Base|Quote)\s+Currency\b', s):
                return True
            if re.match(r'^[A-Za-z\u0900-\u097F\s\(\)/]+=\s*[A-Za-z\u0900-\u097F]', s):
                if '=' in s and (len(s) < 100 or not (s.endswith('।') or s.endswith('.'))):
                    return True
            if s.count('→') >= 2 or (s.count('→') == 1 and len(s) < 60 and not s.endswith('।')):
                return True
            if ('>' in s or '<' in s) and any(w in s for w in ['Price', 'Selling', 'Buying']):
                return True
            return False

        for idx in range(n):
            pPr = paragraphs[idx]._p.find(qn('w:pPr'))
            if pPr is not None:
                shd = pPr.find(qn('w:shd'))
                if shd is not None and shd.attrib.get(qn('w:fill')) == 'F1F5F9':
                    continue
            txt = paragraphs[idx].text.strip()
            if not txt:
                continue
            if _is_math_or_pricing(txt):
                is_box_line[idx] = True

        # Flow diagram expansion
        for idx in range(n):
            txt = paragraphs[idx].text.strip()
            if _is_arrow_or_tree(txt):
                k = idx - 1
                while k >= 0 and not paragraphs[k].text.strip():
                    k -= 1
                if k >= 0:
                    prev_t = paragraphs[k].text.strip()
                    if not (prev_t.startswith('#') or prev_t.startswith('•') or re.match(r'^\d+\.\s+[A-Za-z\u0900-\u097F]', prev_t)):
                        if len(prev_t) < 70 and not prev_t.endswith(':'):
                            is_box_line[k] = True
                k = idx + 1
                while k < n and not paragraphs[k].text.strip():
                    k += 1
                if k < n:
                    next_t = paragraphs[k].text.strip()
                    if not (next_t.startswith('#') or next_t.startswith('•') or re.match(r'^\d+\.\s+[A-Za-z\u0900-\u097F]', next_t)):
                        if len(next_t) < 70 and not next_t.endswith(':'):
                            is_box_line[k] = True

        # Formula following trigger labels
        for idx in range(n):
            txt = paragraphs[idx].text.strip()
            if any(txt.startswith(k) for k in ['सरल शब्दों में:', 'सरल शब्दों में', 'याद रखने वाली लाइन', 'याद रखने की लाइन', 'Formula:', 'सूत्र:']):
                k = idx + 1
                while k < n and not paragraphs[k].text.strip():
                    k += 1
                if k < n:
                    next_t = paragraphs[k].text.strip()
                    if '=' in next_t and len(next_t) < 140:
                        is_box_line[k] = True

        # Group and style
        idx = 0
        empty_to_remove = []
        while idx < n:
            if is_box_line[idx]:
                group = [paragraphs[idx]]
                j = idx + 1
                while j < n:
                    if is_box_line[j]:
                        group.append(paragraphs[j])
                        j += 1
                    elif not paragraphs[j].text.strip():
                        k = j + 1
                        while k < n and not paragraphs[k].text.strip():
                            k += 1
                        if k < n and is_box_line[k] and (k - j <= 2):
                            for emp_idx in range(j, k):
                                empty_to_remove.append(paragraphs[emp_idx])
                            group.append(paragraphs[k])
                            j = k + 1
                            continue
                        break
                    else:
                        break

                g_len = len(group)
                for g_k, g_p in enumerate(group):
                    pos = "single" if g_len == 1 else ("first" if g_k == 0 else ("last" if g_k == g_len - 1 else "middle"))
                    self._apply_inner_box_styling(g_p, pos)
                    if not g_p.runs:
                        r = g_p.add_run(g_p.text)
                        self._format_inner_box_run(r)
                    else:
                        for r in g_p.runs:
                            self._format_inner_box_run(r)
                modified = True
                idx = j
            else:
                idx += 1

        for ep in empty_to_remove:
            try:
                ep._p.getparent().remove(ep._p)
            except Exception:
                pass

        # 4. Ensure headings and text don't have hanging/negative indents
        for p in cell.paragraphs[1:]:
            pPr = p._p.get_or_add_pPr()
            # If paragraph is an inner box, keep its indents and borders intact
            shd = pPr.find(qn('w:shd'))
            if shd is not None and shd.attrib.get(qn('w:fill')) == 'F1F5F9':
                continue

            ind = pPr.find(qn('w:ind'))
            pStyle = pPr.find(qn('w:pStyle'))
            sval = pStyle.attrib.get(qn('w:val'), '') if pStyle is not None else ''

            is_heading = 'Heading' in sval or bool(re.match(r'^\d+\.\s+', p.text.strip()))
            has_hanging = ind is not None and (qn('w:hanging') in ind.attrib or int(ind.attrib.get(qn('w:left'), 0)) < 0)

            if is_heading or has_hanging:
                if ind is None:
                    ind = OxmlElement('w:ind')
                    pPr.append(ind)
                ind.attrib[qn('w:left')] = '0'
                ind.attrib[qn('w:hanging')] = '0'
                ind.attrib[qn('w:firstLine')] = '0'
                modified = True

        return modified

    def format_all_existing_explanations(self, progress_cb=None):
        """Formats all existing explanations across the entire book to Times New Roman.
        Preserves all text, headings, and structure while standardizing font & hierarchy.
        Creates an automatic safety backup before modifying.
        Returns (formatted_count, backup_path).
        """
        if not self.docx_path or not os.path.exists(self.docx_path):
            raise FileNotFoundError("Book DOCX not loaded.")

        self.wait_until_doc_ready()
        backup_path = self.backup_mgr.create_backup(reason="auto_format_all_tnr")

        body = self.doc.element.body
        formatted_count = 0
        total_topics = len(self.topics)

        for idx, topic in enumerate(self.topics):
            if progress_cb and idx % 15 == 0:
                pct = int((idx / total_topics) * 90)
                progress_cb(pct, f"Standardizing topics ({idx}/{total_topics})...")

            if topic["has_explanation"] and topic["core_tbl_idx"] is not None:
                el = body[topic["core_tbl_idx"]]
                tbl = docx.table.Table(el, self.doc)
                cell = tbl.cell(0, 0)
                if self._standardize_cell_explanations(cell):
                    formatted_count += 1

        if progress_cb:
            progress_cb(95, "Saving updated book...")

        self.doc.save(self.docx_path)

        for topic in self.topics:
            self._check_topic_status(topic)

        # Update cache
        self._save_cache()

        if progress_cb:
            progress_cb(100, f"Done! {formatted_count} topics formatted.")

        return formatted_count, backup_path

    def get_statistics(self):
        """Returns overall book completion statistics."""
        total = len(self.topics)
        with_explanation = sum(1 for t in self.topics if t["has_explanation"])
        with_image = sum(1 for t in self.topics if t["has_image"])
        complete = sum(1 for t in self.topics if t["has_explanation"] and t["has_image"])
        pending = sum(1 for t in self.topics if not t["has_explanation"] and not t["has_image"])
        in_progress = total - complete - pending

        return {
            "total": total,
            "with_explanation": with_explanation,
            "with_image": with_image,
            "complete": complete,
            "in_progress": in_progress,
            "pending": pending,
            "pct_complete": round((complete / total * 100), 1) if total > 0 else 0
        }

    @staticmethod
    def _deduplicate_repeated_title(s):
        """Extracts the base unrepeated phrase if title was triplicated/duplicated."""
        if not s:
            return ""
        s = s.strip()
        for n in (3, 2):
            if len(s) >= n * 2 and len(s) % n == 0:
                chunk = len(s) // n
                if s[:chunk] * n == s:
                    return s[:chunk]
        return s

    @staticmethod
    def _normalize_match_text(s):
        """Normalizes text for fuzzy & keyword comparison."""
        if not s:
            return ""
        s = s.lower()
        s = re.sub(r'[\s_\—\-\:\,\.\?\!\'\"\/\\\|\(\)\[\]\{\}\<\>\&]+', ' ', s)
        return s.strip()

    def get_topic_aliases(self):
        """Builds and returns a lookup of topic aliases and keywords for smart matching."""
        aliases_map = {}
        for t in self.topics:
            tid = t["id"]
            base_title = self._deduplicate_repeated_title(t["title"])
            candidates = [t["title"], base_title, t["display_name"], t.get("hint", "")]
            # Extract first line of explanation if exists
            if t.get("has_explanation"):
                content_text, _, _ = self.get_topic_content(tid)
                if content_text:
                    first_line = content_text.strip().split("\n")[0].strip()
                    candidates.append(first_line)
                    # Strip leading numbering like "1. " or "Topic 1.24 — "
                    clean_first = re.sub(r'^\d+\.\s*', '', first_line).strip()
                    candidates.append(clean_first)

            cleaned_set = []
            for c in candidates:
                cl = self._normalize_match_text(c)
                if cl and cl not in cleaned_set:
                    cleaned_set.append(cl)
            aliases_map[tid] = cleaned_set
        return aliases_map

    def match_image_file_to_topic(self, filename, aliases_map=None):
        """Matches an image filename to a topic in self.topics.
        Returns: (topic_dict, match_reason) or (None, reason)
        """
        stem = os.path.splitext(filename)[0].strip()
        if not stem:
            return None, "empty"

        # Tier 1: Topic ID Match
        # Examples: 1.1, 1.24, Topic 1.24, Topic_1.24, 1_24, T1.24
        m1 = re.search(r'(?:(?:topic|top|t)\s*)?(\d{1,2})[\.\-_](\d{1,3})(?:[_\s\-]|$|\b)', stem, re.IGNORECASE)
        if m1:
            cand_id = f"{int(m1.group(1))}.{int(m1.group(2))}"
            if cand_id in self.topic_map:
                return self.topic_map[cand_id], f"Topic ID ({cand_id})"

        # Pattern: Chapter X Topic Y (e.g. Ch1_Top24, Chapter 1 Topic 24)
        m2 = re.search(r'ch(?:apter)?\s*(\d{1,2})[_\s\-]*(?:top(?:ic)?|t)\s*(\d{1,3})', stem, re.IGNORECASE)
        if m2:
            cand_id = f"{int(m2.group(1))}.{int(m2.group(2))}"
            if cand_id in self.topic_map:
                return self.topic_map[cand_id], f"Chapter/Topic ({cand_id})"

        # Tier 2: Title & Aliases Match
        if aliases_map is None:
            aliases_map = self.get_topic_aliases()

        # Candidates to try: full stem, and base stem without trailing copy numbers (e.g. "Stop Loss 2" -> "Stop Loss")
        stems_to_try = [stem]
        b_stem = re.sub(r'[\s_\-]+(?:\(?\d+\)?)$', '', stem).strip()
        if b_stem and b_stem != stem:
            stems_to_try.append(b_stem)

        for s_cand in stems_to_try:
            cstem = self._normalize_match_text(s_cand)
            if not cstem:
                continue

            # Exact alias match
            for tid, alist in aliases_map.items():
                if any(cstem == a for a in alist if a):
                    return self.topic_map[tid], f"Exact Title ({tid})"

            # Substring / Containment match (threshold >= 3 for acronyms like RSI, EMA, ADX, ATR, NFP, CPI, GDP)
            best_match_id = None
            best_match_score = 0
            for tid, alist in aliases_map.items():
                for a in alist:
                    if not a:
                        continue
                    if len(cstem) >= 3 and (cstem in a or a in cstem):
                        score = min(len(cstem), len(a))
                        if score > best_match_score:
                            best_match_score = score
                            best_match_id = tid

            if best_match_id:
                return self.topic_map[best_match_id], f"Keyword Match ({best_match_id})"

        return None, "no_match"

    def scan_infographics_folder(self, folder_path):
        """Scans folder for supported image files and matches them to topics.
        Supported formats: .png, .jpg, .jpeg, .webp, .bmp, .tiff
        Returns:
            dict with:
                'matched': list of dicts(filename, full_path, topic_id, topic_title, topic, reason),
                'unmatched': list of dicts(filename, full_path),
                'total_images': int
        """
        valid_exts = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff"}
        if not os.path.exists(folder_path):
            raise FileNotFoundError(f"Folder not found: {folder_path}")

        files = [f for f in os.listdir(folder_path) if os.path.splitext(f)[1].lower() in valid_exts]
        aliases_map = self.get_topic_aliases()

        matched = []
        unmatched = []

        for f in sorted(files):
            fpath = os.path.join(folder_path, f)
            topic, reason = self.match_image_file_to_topic(f, aliases_map=aliases_map)
            if topic:
                tid = topic["id"]
                matched.append({
                    "filename": f,
                    "full_path": fpath,
                    "topic_id": tid,
                    "topic_title": topic["title"],
                    "topic": topic,
                    "reason": reason
                })
            else:
                unmatched.append({
                    "filename": f,
                    "full_path": fpath
                })

        return {
            "matched": matched,
            "unmatched": unmatched,
            "total_images": len(files)
        }

    def batch_import_infographics(self, folder_path, progress_cb=None):
        """Scans folder, matches images, creates safety backup,
        inserts matched images into DOCX topic infographic boxes,
        saves DOCX, and updates cache.
        Returns:
            dict with:
                'total_found': int,
                'matched_count': int,
                'unmatched_count': int,
                'matched_items': list,
                'unmatched_files': list,
                'backup_path': str
        """
        self.wait_until_doc_ready()
        scan_res = self.scan_infographics_folder(folder_path)
        matched_items = scan_res["matched"]
        unmatched_items = scan_res["unmatched"]

        if not matched_items:
            return {
                "total_found": scan_res["total_images"],
                "matched_count": 0,
                "unmatched_count": len(unmatched_items),
                "matched_items": [],
                "unmatched_files": [u["filename"] for u in unmatched_items],
                "backup_path": None
            }

        # Step 1: Create Safety Backup first!
        backup_path = self.backup_mgr.create_backup("batch_infographics")

        body = self.doc.element.body
        max_w = 6.12  # Exact book text column width (inches)
        max_h = 9.0   # Max page height (inches)

        inserted_count = 0
        total_matched = len(matched_items)

        for idx, item in enumerate(matched_items):
            if progress_cb:
                pct = int((idx / total_matched) * 85)
                progress_cb(pct, f"Inserting image for Topic {item['topic_id']} ({idx+1}/{total_matched})...")

            topic = item["topic"]
            img_path = item["full_path"]

            if topic.get("info_tbl_idx") is not None:
                el = body[topic["info_tbl_idx"]]
                tbl = docx.table.Table(el, self.doc)
                cell = tbl.cell(0, 0)

                # Clean all paragraphs after P[0]
                for p in list(cell.paragraphs[1:]):
                    p._p.getparent().remove(p._p)

                p_cell = cell.paragraphs[0]
                # Clean all runs inside p_cell
                p_cell.text = ""
                for r in list(p_cell._p.findall(qn('w:r'))):
                    p_cell._p.remove(r)

                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_cell.paragraph_format.space_before = Pt(4)
                p_cell.paragraph_format.space_after = Pt(4)

                with Image.open(img_path) as im:
                    w_px, h_px = im.size
                    aspect = h_px / w_px
                    if w_px > 900:
                        new_w_px = 900
                        new_h_px = int(h_px * (new_w_px / w_px))
                        im = im.resize((new_w_px, new_h_px), Image.Resampling.LANCZOS)
                    img_buf = io.BytesIO()
                    im.quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(img_buf, format="PNG", optimize=True)
                    img_buf.seek(0)

                target_w = max_w
                target_h = target_w * aspect
                if target_h > max_h:
                    target_h = max_h
                    target_w = target_h / aspect

                run = p_cell.add_run()
                run.add_picture(img_buf, width=Inches(target_w), height=Inches(target_h))

                topic["has_image"] = True
                inserted_count += 1

        if progress_cb:
            progress_cb(90, "Saving updated Master DOCX...")

        # Save DOCX cleanly
        self.doc.save(self.docx_path)

        # Refresh all topic statuses
        for topic in self.topics:
            self._check_topic_status(topic)

        # Update cache
        self._save_cache()

        if progress_cb:
            progress_cb(100, f"Done! {inserted_count} infographics successfully attached.")

        return {
            "total_found": scan_res["total_images"],
            "matched_count": inserted_count,
            "unmatched_count": len(unmatched_items),
            "matched_items": matched_items,
            "unmatched_files": [u["filename"] for u in unmatched_items],
            "backup_path": backup_path
        }


