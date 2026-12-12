"""
exporters.py - Offline export tools for DOCX, PDF, and Markdown (.md).
100% free, 100% offline. No cloud, no external APIs.
"""

import os
import shutil
from pathlib import Path

# PDF generation using ReportLab
try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak, HRFlowable
    from reportlab.lib.units import inch
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


class BookExporter:
    def __init__(self, book_engine):
        self.engine = book_engine

    def export_docx(self, target_path):
        """Exports a copy of the current DOCX document."""
        if not self.engine.docx_path or not os.path.exists(self.engine.docx_path):
            raise FileNotFoundError("Source DOCX not loaded.")
        shutil.copy2(self.engine.docx_path, target_path)
        return target_path

    def export_markdown(self, target_path):
        """Exports the book's parts, chapters, topics, infographics and core concepts to Markdown."""
        lines = []
        lines.append("# The Complete Guide to Forex Trading — Zero to Master Trading Blueprint (2026)")
        lines.append("**Publisher / Author:** Genius Trading Wallah\n")
        lines.append("---\n")

        current_part = None
        current_chap = None

        for topic in self.engine.topics:
            part = topic["part"]
            chap = topic["chapter"]

            if part != current_part:
                lines.append(f"\n# {part}\n")
                current_part = part

            if chap != current_chap:
                lines.append(f"\n## {chap}\n")
                current_chap = chap

            lines.append(f"\n### {topic['display_name']}")
            if topic["hint"]:
                lines.append(f"*{topic['hint']}*\n")

            # Infographic status
            if topic["has_image"]:
                lines.append("> [!NOTE]\n> **Topic Infographic:** [✓ Infographic Image Embedded in Book]\n")
            else:
                lines.append("> [!NOTE]\n> **Topic Infographic:** [○ Infographic Pending]\n")

            # Core concept explanation
            explanation, _, _ = self.engine.get_topic_content(topic["id"])
            lines.append("#### ◆ CORE CONCEPT\n")
            if explanation:
                lines.append(explanation + "\n")
            else:
                lines.append("*[Explanation Pending / DRAFT SLOT]*\n")

            lines.append("\n---\n")

        with open(target_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        return target_path

    def export_pdf(self, target_path, progress_cb=None):
        """Exports a formatted PDF book using ReportLab."""
        if not REPORTLAB_AVAILABLE:
            raise RuntimeError("ReportLab library not available for offline PDF generation.")

        doc = SimpleDocTemplate(
            target_path,
            pagesize=A4,
            leftMargin=40,
            rightMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CoverTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=22,
            leading=26,
            textColor=colors.HexColor('#0A1A2F'),
            spaceAfter=12
        )
        subtitle_style = ParagraphStyle(
            'CoverSubtitle',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=13,
            leading=16,
            textColor=colors.HexColor('#C9A227'),
            spaceAfter=20
        )
        part_style = ParagraphStyle(
            'PartHeader',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=18,
            leading=22,
            textColor=colors.HexColor('#0A1A2F'),
            spaceBefore=18,
            spaceAfter=8
        )
        chap_style = ParagraphStyle(
            'ChapHeader',
            parent=styles['Heading2'],
            fontName='Helvetica-Bold',
            fontSize=14,
            leading=18,
            textColor=colors.HexColor('#0A1A2F'),
            spaceBefore=14,
            spaceAfter=6
        )
        topic_style = ParagraphStyle(
            'TopicHeader',
            parent=styles['Heading3'],
            fontName='Helvetica-Bold',
            fontSize=12,
            leading=15,
            textColor=colors.HexColor('#C9A227'),
            spaceBefore=10,
            spaceAfter=4
        )
        core_hdr_style = ParagraphStyle(
            'CoreHeader',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=10,
            leading=12,
            textColor=colors.HexColor('#0A1A2F'),
            spaceBefore=6,
            spaceAfter=4
        )
        body_style = ParagraphStyle(
            'Body',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor('#1A1A1A'),
            spaceAfter=4
        )

        story = []

        # Title Block
        story.append(Paragraph("GENIUS TRADING WALLAH", subtitle_style))
        story.append(Paragraph("The Complete Guide to Forex Trading", title_style))
        story.append(Paragraph("Zero to Master Trading Blueprint — 2026", subtitle_style))
        story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#C9A227'), spaceAfter=20))

        current_part = None
        current_chap = None
        total = len(self.engine.topics)

        for idx, topic in enumerate(self.engine.topics):
            if progress_cb and idx % 20 == 0:
                progress_cb(int((idx / total) * 100), f"Building PDF ({idx}/{total})...")

            part = topic["part"]
            chap = topic["chapter"]

            if part != current_part:
                story.append(Spacer(1, 10))
                story.append(Paragraph(part, part_style))
                story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#0A1A2F'), spaceAfter=10))
                current_part = part

            if chap != current_chap:
                story.append(Paragraph(chap, chap_style))
                current_chap = chap

            story.append(Paragraph(topic["display_name"], topic_style))
            if topic["hint"]:
                story.append(Paragraph(f"<i>{topic['hint']}</i>", body_style))

            explanation, pil_img, _ = self.engine.get_topic_content(topic["id"])

            # Infographic status
            info_status = "✓ Infographic Image Attached" if topic["has_image"] else "○ Infographic Image Pending"
            story.append(Paragraph(f"<b>[Topic Infographic]</b> {info_status}", body_style))

            # Core Concept Box
            story.append(Paragraph("◆ CORE CONCEPT", core_hdr_style))
            if explanation:
                for line in explanation.split("\n"):
                    if line.strip():
                        story.append(Paragraph(line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"), body_style))
            else:
                story.append(Paragraph("<i>[Explanation Pending / Draft Slot]</i>", body_style))

            story.append(Spacer(1, 8))

        doc.build(story)
        return target_path
