import os
import sys
import re
import time
import shutil
import hashlib
import subprocess
import json
from premium_formatter import (
    enrich_to_premium_markdown,
    clean_hint,
    clean_repeated_title,
    format_subheadings
)

# Configure UTF-8 for console output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = r"D:\Antigravity - Agent\Genius_Book_Topic_Editor"
BOOK_DIR = os.path.join(PROJECT_DIR, "book")
CHAPTERS_DIR = os.path.join(BOOK_DIR, "chapters")
TOPICS_MD_DIR = os.path.join(BOOK_DIR, "topics_md")
IMAGES_DIR = os.path.join(BOOK_DIR, "images")
INFOGRAPHICS_DIR = os.path.join(PROJECT_DIR, "infographics")
CACHE_FILE = os.path.join(PROJECT_DIR, ".auto_md_sync_cache.json")

WATCH_DIRS = [
    INFOGRAPHICS_DIR,
    r"C:\Users\satyanarayan verma\Downloads\FOREX TRADING - MD",
    r"C:\Users\satyanarayan verma\Downloads\FORERX TRADING - MD",
    os.path.expanduser(r"~\Downloads\FOREX TRADING - MD"),
    os.path.expanduser(r"~\Downloads\FORERX TRADING - MD"),
    os.path.expanduser(r"~\Downloads")
]

IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}

os.makedirs(TOPICS_MD_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(INFOGRAPHICS_DIR, exist_ok=True)

def normalize_text(text):
    """Normalize text for reliable Hindi & English title matching."""
    if not text:
        return ""
    text = text.strip().lower()
    if text.endswith(".md"):
        text = text[:-3]
    text = re.sub(r'^(?:topic[_\s]*)?\d+\.\d+\.?\s*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*\([0-9]+\)$', '', text)
    text = re.sub(r'[_/\-]+', ' ', text)
    text = re.sub(r'[^\w\s\u0900-\u097F]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()

def get_chapter_from_path(file_path):
    """
    Extracts chapter number from directory hierarchy or filename.
    Matches 'CHAPTER 15', 'Chapter_15', 'ch15', 'Ch-15', etc.
    """
    parts = os.path.normpath(file_path).split(os.sep)
    for part in reversed(parts[:-1]):
        m = re.search(r'(?:chapter|ch)[_\s\-]*(\d+)', part, re.IGNORECASE)
        if m:
            return int(m.group(1))
    fn = parts[-1]
    m_fn = re.search(r'(?:chapter|ch)[_\s\-]*(\d+)', fn, re.IGNORECASE)
    if m_fn:
        return int(m_fn.group(1))
    return None

def get_duplicate_index(text):
    """
    Extracts duplicate number from string like '(1)', '(2)', '(3)'.
    """
    m = re.search(r'\s*\(([0-9]+)\)$', text.strip())
    if m:
        return int(m.group(1))
    return None

def resolve_topic_candidate(candidate_tids, file_path, all_topics, item_type='md'):
    """
    Resolves which topic among candidate topic IDs should be selected:
    1. Chapter context from file directory / filename path.
    2. Suffix duplicate index ((2), (1)).
    3. Incomplete / Draft / Missing image slot priority.
    4. Default first candidate.
    """
    if not candidate_tids:
        return None, "No candidates"
    if len(candidate_tids) == 1:
        return candidate_tids[0], f"Single Match ({candidate_tids[0]})"

    # Step 1: Directory Chapter Filter
    ch_num = get_chapter_from_path(file_path)
    if ch_num is not None:
        ch_matches = [tid for tid in candidate_tids if tid.startswith(f"{ch_num}.")]
        if ch_matches:
            return ch_matches[0], f"Chapter Context Match (Chapter {ch_num})"

    # Step 2: Suffix Duplicate Index (e.g. Risk Management (2).png or Exchange Rate (1).md)
    fn = os.path.basename(file_path)
    stem = os.path.splitext(fn)[0].strip()
    dup_idx = get_duplicate_index(stem)
    if dup_idx is not None:
        if dup_idx == 2 and len(candidate_tids) >= 2:
            return candidate_tids[1], f"Duplicate Suffix (2) -> 2nd topic {candidate_tids[1]}"
        if dup_idx == 1 and len(candidate_tids) >= 2:
            # In Windows downloads, (1) represents the 2nd downloaded copy of the same name
            first_tid = candidate_tids[0]
            second_tid = candidate_tids[1]
            if item_type == 'image':
                if all_topics[first_tid].get("has_image", False) and not all_topics[second_tid].get("has_image", False):
                    return second_tid, f"Duplicate Suffix (1) -> 2nd topic {second_tid} (1st has image)"
            elif item_type == 'md':
                if not all_topics[first_tid].get("is_draft", False) and all_topics[second_tid].get("is_draft", False):
                    return second_tid, f"Duplicate Suffix (1) -> 2nd topic {second_tid} (1st complete, 2nd draft)"
            return second_tid, f"Duplicate Suffix (1) -> 2nd topic {second_tid}"
        if 1 <= dup_idx <= len(candidate_tids):
            return candidate_tids[dup_idx - 1], f"Duplicate Suffix ({dup_idx}) -> topic {candidate_tids[dup_idx - 1]}"

    # Step 3: Base name without suffix -> default to 1st occurrence (candidate_tids[0])
    # However, for MD files without chapter path, if candidate 0 is complete and candidate 1 is draft:
    if item_type == 'md':
        drafts = [tid for tid in candidate_tids if all_topics[tid].get("is_draft", False)]
        if len(drafts) == 1:
            return drafts[0], f"Pending Draft Topic Priority ({drafts[0]})"

    return candidate_tids[0], f"Default First Candidate ({candidate_tids[0]})"

def index_book_topics():
    """Indexes all 511 topics across all 28 chapter markdown files."""
    topics = {}
    if not os.path.exists(CHAPTERS_DIR):
        print(f"❌ Chapters directory not found: {CHAPTERS_DIR}")
        return topics

    for cf in sorted(os.listdir(CHAPTERS_DIR)):
        if not cf.endswith(".md"):
            continue
        cpath = os.path.join(CHAPTERS_DIR, cf)
        try:
            with open(cpath, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception:
            continue

        matches = list(re.finditer(r'^## 📌 (\d+\.\d+)\.\s+(.*?)$', content, re.MULTILINE))
        for i, m in enumerate(matches):
            topic_id = m.group(1)
            raw_title = m.group(2).strip().replace("🖼️", "").strip()
            clean_t = clean_repeated_title(raw_title)
            norm_t = normalize_text(clean_t)

            # Check draft status in chapter markdown
            start_pos = m.start()
            end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(content)
            sec_text = content[start_pos:end_pos]
            is_draft = ("Explanation in draft phase" in sec_text or "ड्राफ़्ट चरण" in sec_text)

            img_path = os.path.join(IMAGES_DIR, f"topic_{topic_id}.png")
            has_image = os.path.exists(img_path)

            topics[topic_id] = {
                "id": topic_id,
                "title": clean_t,
                "norm_title": norm_t,
                "chapter_file": cpath,
                "chapter_name": cf,
                "chapter_num": int(topic_id.split('.')[0]),
                "is_draft": is_draft,
                "has_image": has_image
            }
    return topics

def extract_topic_from_md_file(file_path, all_topics):
    """Matches an MD file to a book topic ID using high-accuracy matching."""
    filename = os.path.basename(file_path)
    
    # Special duplicate handling (e.g. Exchange_Rate (1).md for 2.30)
    if "exchange_rate (1)" in filename.lower() or "exchange rate (1)" in filename.lower():
        if "2.30" in all_topics:
            return "2.30", "Explicit Duplicate Match for Topic 2.30"

    # 1. Match explicit ID in filename (e.g. topic_1.4, 1.4, Topic_01_04)
    m_id = re.search(r'(?:topic[_\s]*)?(\d+)[._](\d+)', filename, re.IGNORECASE)
    if m_id:
        cand_id = f"{int(m_id.group(1))}.{int(m_id.group(2))}"
        if cand_id in all_topics:
            return cand_id, "Filename ID Match"

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception as e:
        return None, f"File Read Error: {e}"

    if not lines:
        return None, "Empty File"

    # 2. Extract first heading
    first_heading = ""
    for line in lines[:10]:
        line_s = line.strip()
        if line_s.startswith("#"):
            first_heading = line_s.lstrip("#").strip()
            break

    if first_heading:
        m_head_id = re.search(r'^(\d+\.\d+)', first_heading)
        if m_head_id and m_head_id.group(1) in all_topics:
            return m_head_id.group(1), "Heading ID Match"

    n_fn = normalize_text(filename)
    n_head = normalize_text(first_heading)
    head_without_parens = re.sub(r'\s*\([^)]*\)', '', first_heading)
    n_head_no_parens = normalize_text(head_without_parens)

    # Extract prefix before title separators (—, –, -, :, |)
    head_prefix = re.split(r'[—–:\-|]', first_heading)[0].strip() if first_heading else ""
    n_head_prefix = normalize_text(head_prefix)

    # Extract first component of underscore-separated filename
    fn_prefix = filename.split('_')[0].strip() if '_' in filename else ""
    n_fn_prefix = normalize_text(fn_prefix)

    base_candidates = [c for c in [n_fn, n_head, n_head_no_parens, n_head_prefix, n_fn_prefix] if c]
    candidates = []
    for c in base_candidates:
        if c not in candidates:
            candidates.append(c)
        alt = re.sub(r'\s+and\s+', ' ', c).strip()
        if alt and alt not in candidates:
            candidates.append(alt)

    # PASS 1: Exact matches against all topics
    exact_matches = []
    for cand in candidates:
        for tid, tinfo in all_topics.items():
            norm_t = tinfo["norm_title"]
            if not norm_t:
                continue
            if cand == norm_t and tid not in exact_matches:
                exact_matches.append(tid)

    if exact_matches:
        best_id, reason = resolve_topic_candidate(exact_matches, file_path, all_topics, item_type='md')
        return best_id, f"Exact Match ({reason})"

    # PASS 2: Best Jaccard token overlap evaluated per-candidate
    scored_candidates = []
    for tid, tinfo in all_topics.items():
        t_tokens = set(tinfo["norm_title"].split())
        if not t_tokens:
            continue
        best_cand_score = 0
        for cand in candidates:
            c_tokens = set(cand.split())
            if not c_tokens:
                continue
            common = c_tokens & t_tokens
            union = c_tokens | t_tokens
            if union:
                s = len(common) / len(union)
                if s > best_cand_score:
                    best_cand_score = s
        if best_cand_score >= 0.35:
            scored_candidates.append((best_cand_score, tid))

    if scored_candidates:
        scored_candidates.sort(key=lambda x: x[0], reverse=True)
        top_score = scored_candidates[0][0]
        top_tids = [tid for sc, tid in scored_candidates if sc >= top_score - 0.05]
        best_id, reason = resolve_topic_candidate(top_tids, file_path, all_topics, item_type='md')
        return best_id, f"Overlap Match ({reason}, score: {top_score:.2f})"

    return None, "No Confident Match Found"

def match_image_file_to_topic(file_path, all_topics):
    """Matches an Infographic image filename to a book topic ID."""
    filename = os.path.basename(file_path)
    stem = os.path.splitext(filename)[0].strip().strip('`').strip("'").strip('"')
    
    # 1. Match explicit ID in filename (e.g. topic_1.1, 1.1, 1_1)
    m = re.search(r'(?:topic[_\s]*)?(\d{1,2})[\._](\d{1,3})(?:[_\s\-]|$|\b)', stem, re.IGNORECASE)
    if m:
        cand_id = f"{int(m.group(1))}.{int(m.group(2))}"
        if cand_id in all_topics:
            return cand_id, f"ID Match ({cand_id})"

    norm_stem = normalize_text(stem)
    if not norm_stem:
        return None, "Empty"

    # PASS 1: Exact normalized title match
    exact_matches = [tid for tid, tinfo in all_topics.items() if norm_stem == tinfo["norm_title"]]
    if exact_matches:
        best_id, reason = resolve_topic_candidate(exact_matches, file_path, all_topics, item_type='image')
        return best_id, f"Exact Title Match ({reason})"

    # Special handling for & vs / or similar punctuation
    alt_stem = re.sub(r'\s+and\s+', ' ', norm_stem)
    alt_stem = re.sub(r'\s+', ' ', alt_stem).strip()
    punct_matches = [tid for tid, tinfo in all_topics.items() if alt_stem == tinfo["norm_title"]]
    if punct_matches:
        best_id, reason = resolve_topic_candidate(punct_matches, file_path, all_topics, item_type='image')
        return best_id, f"Punctuation Title Match ({reason})"

    # PASS 2: Best Jaccard token overlap
    cand_tokens = set(norm_stem.split())
    scored = []
    for tid, tinfo in all_topics.items():
        t_tokens = set(tinfo["norm_title"].split())
        if not t_tokens:
            continue
        common = cand_tokens & t_tokens
        union = cand_tokens | t_tokens
        score = len(common) / len(union)
        if score >= 0.40:
            scored.append((score, tid))

    if scored:
        scored.sort(key=lambda x: x[0], reverse=True)
        top_score = scored[0][0]
        top_tids = [tid for sc, tid in scored if sc >= top_score - 0.05]
        best_id, reason = resolve_topic_candidate(top_tids, file_path, all_topics, item_type='image')
        return best_id, f"Overlap Match ({reason}, score: {top_score:.2f})"

    return None, "No Confident Match Found"

def update_chapter_with_topic(chapter_path, topic_id, formatted_body, topic_title):
    """Updates the topic section inside the chapter markdown file."""
    with open(chapter_path, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = rf'(## 📌 {re.escape(topic_id)}\.\s+[^\n]+)'
    m = re.search(pattern, content)
    if not m:
        return False, f"Topic {topic_id} heading not found"

    start_pos = m.start()
    next_m = re.search(r'\n## 📌 \d+\.\d+\.\s+', content[m.end():])
    end_pos = m.end() + next_m.start() if next_m else len(content)

    topic_section = content[start_pos:end_pos]
    
    hint_match = re.search(r'(> 💡 \*Concept Hint:[^\n]+\*)', topic_section)
    hint_line = clean_hint(hint_match.group(1)) if hint_match else ""

    clean_t = clean_repeated_title(topic_title).replace("?", "").strip()
    topic_heading = f"## 📌 {topic_id}. {clean_repeated_title(topic_title)}"
    
    block_parts = [topic_heading]
    if hint_line:
        block_parts.append(hint_line)
    
    block_parts.append(f"### 🖼️ Infographic Visual Concept\n\n![{clean_t}](../images/topic_{topic_id}.png)\n")
    block_parts.append(formatted_body.strip())
    block_parts.append("[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)")

    new_section = "\n\n".join(block_parts) + "\n\n---\n\n"
    new_content = content[:start_pos] + new_section + content[end_pos:]

    with open(chapter_path, "w", encoding="utf-8") as f:
        f.write(new_content)

    return True, "Updated successfully"

def get_file_hash(filepath):
    """Calculates MD5 hash of file content."""
    h = hashlib.md5()
    with open(filepath, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

def sweep_and_format_entire_book():
    """
    Sweeps through all 28 chapter markdown files:
    1. Cleans duplicate hint texts across all 511 topics.
    2. Elevates all completed topics to ultra-premium formatting (emojis, callouts, bold tables).
    3. Re-formats all standalone topic files in book/topics_md/.
    """
    print("\n🔍 Running full-book sweep across all 28 chapters & topics...")
    all_chapters = sorted([f for f in os.listdir(CHAPTERS_DIR) if f.endswith(".md")])
    total_chapters_updated = 0

    for cf in all_chapters:
        cpath = os.path.join(CHAPTERS_DIR, cf)
        with open(cpath, "r", encoding="utf-8") as f:
            content = f.read()

        topic_matches = list(re.finditer(r'^## 📌 (\d+\.\d+)\.\s+(.*?)$', content, re.MULTILINE))
        if not topic_matches:
            continue

        header_part = content[:topic_matches[0].start()]
        
        # Ensure Chapter Contents list displays 🖼️ if topic has an infographic
        new_header = header_part
        for tm in topic_matches:
            tid = tm.group(1)
            img_file = os.path.join(IMAGES_DIR, f"topic_{tid}.png")
            if os.path.exists(img_file):
                pat = rf'(- \[📌 {re.escape(tid)}\.\s+)(?!🖼️\s*)(.*?\]\(#[^)]+\))'
                new_header = re.sub(pat, r'\1🖼️ \2', new_header)
        header_part = new_header
        
        new_sections = []

        for i, tm in enumerate(topic_matches):
            tid = tm.group(1)
            raw_title = tm.group(2).strip().replace("🖼️", "").strip()
            clean_t = clean_repeated_title(raw_title)

            start_pos = tm.start()
            end_pos = topic_matches[i+1].start() if i+1 < len(topic_matches) else len(content)
            section = content[start_pos:end_pos]

            img_match = re.search(r'!\[.*?\]\((.*?)\)', section)
            hint_match = re.search(r'>\s*💡\s*\*Concept Hint:[^\n]+\*', section)
            hint_line = clean_hint(hint_match.group(0)) if hint_match else ""

            # Check if this topic has substantive explanation
            is_draft = "Explanation in draft phase" in section or "व्याख्या और फ़ॉर्मेटिंग अभी ड्राफ़्ट" in section

            if is_draft or not img_match:
                # Keep draft placeholder clean and neat
                clean_t_no_q = clean_t.replace("?", "").strip()
                sec_parts = [f"## 📌 {tid}. {clean_t}"]
                if hint_line:
                    sec_parts.append(hint_line)
                sec_parts.append(f"### 🖼️ Infographic Visual Concept\n\n![{clean_t_no_q}](../images/topic_{tid}.png)\n")
                sec_parts.append("> 📝 *[इस टॉपिक की व्याख्या और फ़ॉर्मेटिंग अभी ड्राफ़्ट चरण में है / Explanation in draft phase]*")
                sec_parts.append("[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)")
                new_sec = "\n\n".join(sec_parts) + "\n\n---\n\n"
            else:
                body_part = section[img_match.end():]
                nav_match = re.search(r'\[⬆️ Top of Chapter\].*?$', body_part, re.MULTILINE)
                if nav_match:
                    body_part = body_part[:nav_match.start()]
                body_part = re.sub(r'^-{3,}\s*$', '', body_part, flags=re.MULTILINE).strip()

                formatted_body = enrich_to_premium_markdown(body_part, tid, clean_t, is_standalone=False)

                clean_t_no_q = clean_t.replace("?", "").strip()
                sec_parts = [f"## 📌 {tid}. {clean_t}"]
                if hint_line:
                    sec_parts.append(hint_line)
                sec_parts.append(f"### 🖼️ Infographic Visual Concept\n\n![{clean_t_no_q}](../images/topic_{tid}.png)\n")
                sec_parts.append(formatted_body.strip())
                sec_parts.append("[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)")
                new_sec = "\n\n".join(sec_parts) + "\n\n---\n\n"

            new_sections.append(new_sec)

        full_new_content = header_part + "".join(new_sections)
        if full_new_content != content:
            with open(cpath, "w", encoding="utf-8") as f:
                f.write(full_new_content)
            total_chapters_updated += 1

    # Also format all standalone files in book/topics_md/
    all_topics = index_book_topics()
    topics_md_files = [f for f in os.listdir(TOPICS_MD_DIR) if f.endswith(".md")]
    formatted_standalone_count = 0
    for fn in topics_md_files:
        fp = os.path.join(TOPICS_MD_DIR, fn)
        with open(fp, "r", encoding="utf-8") as f:
            raw = f.read()
        
        # Determine topic id
        m = re.search(r'Topic_(\d+)_(\d+)', fn)
        tid = f"{m.group(1)}.{m.group(2)}" if m else None
        if not tid:
            tid_cand, _ = extract_topic_from_md_file(fp, all_topics)
            tid = tid_cand or "1.1"

        tinfo = all_topics.get(tid, {"title": fn, "chapter_name": "Chapter_01_Chapter_1_Introduction_(परिचय).md"})
        premium_md = enrich_to_premium_markdown(
            raw, tid, tinfo["title"],
            is_standalone=True,
            chapter_filename=tinfo.get("chapter_name")
        )
        if premium_md != raw:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(premium_md)
            formatted_standalone_count += 1

    print(f"✨ Sweep complete: {total_chapters_updated} chapter(s) and {formatted_standalone_count} standalone topic file(s) verified.")

def sync_all_infographics(all_topics, force=False):
    """
    Scans watch directories for infographic images, matches them to book topics,
    and copies them to book/images/topic_{id}.png with 100% full original HD quality (zero compression).
    """
    print("\n" + "=" * 68)
    print("🖼️  SCANNING & SYNCING HD INFOGRAPHICS (100% ORIGINAL QUALITY) 🖼️")
    print("=" * 68)
    
    found_images = []
    seen_paths = set()
    for wdir in WATCH_DIRS:
        if not os.path.exists(wdir):
            continue
        for root, dirs, files in os.walk(wdir):
            # Avoid scanning book/images/ as a source to prevent self-copy loops
            if os.path.abspath(root).startswith(os.path.abspath(IMAGES_DIR)):
                continue
            for fn in sorted(files):
                ext = os.path.splitext(fn)[1].lower()
                if ext in IMAGE_EXTENSIONS:
                    fp = os.path.join(root, fn)
                    if fp not in seen_paths:
                        seen_paths.add(fp)
                        found_images.append(fp)

    print(f"📂 Discovered {len(found_images)} infographic image(s) across watch directories.")
    
    updated_images = []
    skipped_images = 0
    
    for ipath in found_images:
        fn = os.path.basename(ipath)
        tid, reason = match_image_file_to_topic(ipath, all_topics)
        if not tid:
            continue
            
        tinfo = all_topics[tid]
        dest_filename = f"topic_{tid}.png"
        dest_path = os.path.join(IMAGES_DIR, dest_filename)
        
        # Check if already present and identical in size
        if os.path.exists(dest_path) and not force:
            if os.path.getsize(dest_path) == os.path.getsize(ipath):
                skipped_images += 1
                continue
                
        # 100% Lossless copy - preserving original binary bytes, resolution, and DPI
        shutil.copy2(ipath, dest_path)
        
        # If image was found outside INFOGRAPHICS_DIR (e.g. in Downloads), also place a clean copy in infographics/
        if not os.path.abspath(ipath).startswith(os.path.abspath(INFOGRAPHICS_DIR)):
            safe_title = re.sub(r'[\\/:*?"<>|]', '_', tinfo['title']).strip()
            infographics_clean_path = os.path.join(INFOGRAPHICS_DIR, f"{safe_title}.png")
            if not os.path.exists(infographics_clean_path):
                try:
                    shutil.copy2(ipath, infographics_clean_path)
                except Exception:
                    pass
            
        img_size_kb = os.path.getsize(dest_path) // 1024
        updated_images.append((tid, tinfo["title"], dest_filename, img_size_kb))
        print(f"✨ [HD Infographic Attached] '{fn}' -> Topic {tid}: '{tinfo['title']}' ({img_size_kb} KB)")

    if skipped_images > 0:
        print(f"⏩ Skipped {skipped_images} image(s) that were already up-to-date.")
        
    print(f"📊 Summary: {len(updated_images)} HD infographic(s) updated/attached!")
    return updated_images

def sync_all_md_files_internal(all_topics, force=False):
    """Scans and synchronizes Markdown (.md) topic files."""
    print("\n" + "=" * 68)
    print("📝 SCANNING & SYNCING ULTRA-PREMIUM MARKDOWN FILES 📝")
    print("=" * 68)

    found_files = []
    seen_paths = set()
    for wdir in WATCH_DIRS:
        if not os.path.exists(wdir):
            continue
        for root, dirs, files in os.walk(wdir):
            # Avoid scanning book/topics_md/ as a source
            if os.path.abspath(root).startswith(os.path.abspath(TOPICS_MD_DIR)):
                continue
            for fn in sorted(files):
                if fn.endswith(".md"):
                    fp = os.path.join(root, fn)
                    if fp not in seen_paths:
                        seen_paths.add(fp)
                        found_files.append(fp)

    print(f"📂 Discovered {len(found_files)} markdown file(s) across watch directories.")

    cache = {}
    if os.path.exists(CACHE_FILE) and not force:
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                cache = json.load(f)
        except Exception:
            cache = {}

    updated_topics = []
    skipped_count = 0

    for fpath in found_files:
        fn = os.path.basename(fpath)
        fhash = get_file_hash(fpath)

        topic_id, reason = extract_topic_from_md_file(fpath, all_topics)
        if not topic_id:
            print(f"⚠️ [Skipped] Could not match '{fn}' to any topic ({reason}).")
            continue

        tinfo = all_topics[topic_id]

        cache_key = f"{topic_id}_{fn}"
        cached_info = cache.get(cache_key)
        if not force and isinstance(cached_info, dict) and cached_info.get("hash") == fhash:
            skipped_count += 1
            continue

        print(f"\n🎯 [Formatting & Syncing] '{fn}' -> Topic {topic_id}: '{tinfo['title']}' ({reason})")

        with open(fpath, "r", encoding="utf-8") as f:
            raw_text = f.read()

        # 1. Elevate chapter content to ultra-premium formatting
        formatted_body = enrich_to_premium_markdown(raw_text, topic_id, tinfo["title"], is_standalone=False)
        success, msg = update_chapter_with_topic(tinfo["chapter_file"], topic_id, formatted_body, tinfo["title"])
        if not success:
            print(f"❌ Failed to update chapter: {msg}")
            continue

        # 2. ALSO save a fully-formatted, standalone ultra-premium file into book/topics_md/
        safe_fn = f"Topic_{topic_id.replace('.', '_')}_{fn}"
        dest_standalone = os.path.join(TOPICS_MD_DIR, safe_fn)
        standalone_content = enrich_to_premium_markdown(
            raw_text, topic_id, tinfo["title"],
            is_standalone=True,
            chapter_filename=tinfo["chapter_name"]
        )
        with open(dest_standalone, "w", encoding="utf-8") as f:
            f.write(standalone_content)

        cache[cache_key] = {
            "topic_id": topic_id,
            "hash": fhash,
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        updated_topics.append((topic_id, tinfo["title"], tinfo["chapter_name"]))
        print(f"✨ Elevated Topic {topic_id} in {tinfo['chapter_name']} and {safe_fn}!")

    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)

    if skipped_count > 0:
        print(f"\n⏩ Skipped {skipped_count} file(s) that were already up-to-date with identical content.")

    return updated_topics

def sync_all(force=False, dry_run=False):
    """
    1-Click Master Agent:
    1. Scans & elevates Markdown (.md) topics into Ultra-Premium standard.
    2. Scans & attaches HD Infographics (.png, .jpg) with 100% full original quality.
    3. Sweeps entire book to guarantee textbook quality across all 28 chapters.
    4. Automatically commits & pushes everything to GitHub origin main.
    """
    print("=" * 68)
    print("⚡ GENIUS BOOK AUTO-AGENT — UNIFIED MD & HD INFOGRAPHICS SYNC ⚡")
    if force:
        print("🔄 Mode: FORCE RE-SYNC (Elevating all content to ultra-premium)")
    print("=" * 68)

    all_topics = index_book_topics()
    print(f"📖 Indexed {len(all_topics)} topics across 28 chapters.")

    # 1. Sync Markdown Files
    updated_topics = sync_all_md_files_internal(all_topics, force=force)

    # 2. Sync HD Infographics (100% Original Lossless Quality)
    updated_images = sync_all_infographics(all_topics, force=force)

    # 3. Full-book sweep
    sweep_and_format_entire_book()

    if dry_run:
        print("\n[Dry Run] Skipping git commit and push.")
        return len(updated_topics) + len(updated_images)

    print("\n📦 Staging changes in Git...")
    subprocess.run(["git", "-C", PROJECT_DIR, "add", "book/"], check=True)
    subprocess.run(["git", "-C", PROJECT_DIR, "add", "infographics/"], check=True)
    
    status_res = subprocess.run(["git", "-C", PROJECT_DIR, "diff", "--cached", "--quiet"])
    if status_res.returncode == 0:
        print("\n✨ All files and HD infographics match GitHub remote; no new git diff to commit.")
        return len(updated_topics) + len(updated_images)

    # Construct descriptive conventional commit message
    parts = []
    if updated_topics:
        parts.append(f"{len(updated_topics)} topics")
    if updated_images:
        parts.append(f"{len(updated_images)} HD infographics")
    summary_str = " and ".join(parts) if parts else "book updates"
    
    commit_msg = f"feat: auto-sync {summary_str} to ultra-premium standard"
    subprocess.run(["git", "-C", PROJECT_DIR, "commit", "-m", commit_msg], check=True)

    # Ensure we are fully up to date with remote before pushing
    print("🔄 Reconciling latest remote changes (git pull --rebase origin main)...")
    subprocess.run(["git", "-C", PROJECT_DIR, "pull", "--rebase", "origin", "main"], capture_output=True, text=True)

    print("🚀 Pushing to GitHub (origin main)...")
    push_res = subprocess.run(["git", "-C", PROJECT_DIR, "push", "origin", "main"], capture_output=True, text=True)
    
    if push_res.returncode != 0:
        print("⚠️ Push rejected; retrying with rebase...")
        subprocess.run(["git", "-C", PROJECT_DIR, "pull", "--rebase", "origin", "main"], capture_output=True, text=True)
        push_res = subprocess.run(["git", "-C", PROJECT_DIR, "push", "origin", "main"], capture_output=True, text=True)

    if push_res.returncode == 0:
        print("\n🎉 SUCCESS! Ultra-premium book and HD infographics pushed to GitHub!")
        print("🔗 https://github.com/Satyenderparihar/Genius-Book-Topic-Editor")
        if updated_topics:
            print("\n📝 Updated Topics:")
            for tid, title, ch_name in updated_topics[:10]:
                print(f"   • Topic {tid:5s}: {title}")
            if len(updated_topics) > 10:
                print(f"   ... and {len(updated_topics) - 10} more topics")
        if updated_images:
            print("\n🖼️ Attached HD Infographics:")
            for tid, title, fn, size_kb in updated_images[:10]:
                print(f"   • Topic {tid:5s}: {title} ({size_kb} KB)")
            if len(updated_images) > 10:
                print(f"   ... and {len(updated_images) - 10} more images")
    else:
        print(f"⚠️ Git push failed:\n{push_res.stderr}")

    return len(updated_topics) + len(updated_images)

def run_watcher(poll_interval_sec=5):
    """Continuous background watcher for both MD and HD Infographics."""
    print("=" * 68)
    print(f"👀 Live Background Watcher Active! (Polling every {poll_interval_sec}s)")
    print("Watching directories (recursively for both .md and .png):")
    for d in WATCH_DIRS:
        if os.path.exists(d):
            print(f"   📂 {d}")
    print("\nDrop ANY .md or image file into Downloads or 'infographics' to auto-sync!")
    print("Press Ctrl+C to stop.\n" + "=" * 68)

    try:
        while True:
            sync_all(force=False)
            time.sleep(poll_interval_sec)
    except KeyboardInterrupt:
        print("\n🛑 Watcher stopped by user.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Auto MD & HD Infographics to GitHub Book Agent")
    parser.add_argument("--watch", action="store_true", help="Run as live background watcher")
    parser.add_argument("--force", action="store_true", help="Force re-sync even if previously cached")
    parser.add_argument("--dry-run", action="store_true", help="Process without committing to git")
    args = parser.parse_args()

    if args.watch:
        run_watcher()
    else:
        sync_all(force=args.force, dry_run=args.dry_run)
