import re

def clean_repeated_title(title):
    """Cleans up duplicate repetitions in titles like 'Forex Trading के प्रकारForex Trading के प्रकार'."""
    if not title:
        return ""
    t = title.strip()
    half = len(t) // 2
    if half > 3 and t[:half] == t[half:]:
        return t[:half].strip()
    rep_m = re.match(r'^(.{4,100}?)\1+$', t)
    if rep_m:
        return rep_m.group(1).strip()
    return t

def clean_hint(hint_text):
    """Cleans up duplicate repetitions in concept hints."""
    if not hint_text:
        return ""
    hint_clean = hint_text.strip()
    m = re.search(r'>\s*💡\s*\*Concept Hint:\s*(.*?)\*', hint_clean)
    if m:
        core = m.group(1).strip()
        one_third = len(core) // 3
        if one_third > 4 and core[:one_third] == core[one_third:2*one_third] == core[2*one_third:]:
            return f"> 💡 *Concept Hint: {core[:one_third].strip()}*"
        one_half = len(core) // 2
        if one_half > 4 and core[:one_half] == core[one_half:]:
            return f"> 💡 *Concept Hint: {core[:one_half].strip()}*"
        rep_m = re.match(r'^(.{6,200}?)\1+$', core)
        if rep_m:
            return f"> 💡 *Concept Hint: {rep_m.group(1).strip()}*"
    return hint_clean

def format_subheadings(text):
    """Replaces numbered subheadings (### 1. Title) with contextual emoji subheadings (### 🎯 Title)."""
    def replace_subheading(m):
        raw_head = m.group(1).strip()
        # Thoroughly strip all forms of leading numbers, dots, hyphens, colons (1., 1.1, 1), 1 -, 1:)
        clean_head = re.sub(r'^(?:\d+[\.\)\-:\s]*)+', '', raw_head).strip()
        
        # Check if already has an emoji at the start
        emoji_match = re.match(r'^([\U00010000-\U0010ffff]|\ud83c[\udf00-\udfff]|\ud83d[\ud000-\udfff]|\ud83e[\ud000-\udfff]|[🎯📊💡⚙️⚠️🌟⚖️🚀📚❓📋🧠📌🏢])\s*', clean_head)
        current_emoji = None
        if emoji_match:
            current_emoji = emoji_match.group(0).strip()
            clean_head = clean_head[emoji_match.end():].strip()

        h_lower = clean_head.lower()
        if any(w in h_lower for w in ['परिभाषा', 'definition', 'परिचय', 'meaning', 'अर्थ', 'क्या है', 'what is', 'कांसेप्ट', 'concept', 'पहचान']):
            emoji = '🎯'
        elif any(w in h_lower for w in ['मुख्य अंतर', 'अंतर', 'vs', 'तुलना', 'comparison', 'फर्क', 'difference', 'प्रकार', 'types', 'वर्गीकरण', 'रूप', 'forms', 'श्रेणी']):
            emoji = '📊'
        elif any(w in h_lower for w in ['उदाहरण', 'example', 'scenario', 'केस स्टडी', 'मंडी', 'दुकानदार', 'सब्जी', 'इलस्ट्रेशन']):
            emoji = '💡'
        elif any(w in h_lower for w in ['काम करता है', 'कार्यप्रणाली', 'how it works', 'mechanism', 'प्रक्रिया', 'process', 'कदम', 'steps', 'कार्य', 'function', 'medium', 'exchange']):
            emoji = '⚙️'
        elif any(w in h_lower for w in ['जोखिम', 'risk', 'नुकसान', 'disadvantage', 'हानि', 'खतरा', 'drawback', 'चुनौती', 'volatility']):
            emoji = '⚠️'
        elif any(w in h_lower for w in ['फायदे', 'लाभ', 'advantage', 'benefit', 'महत्व', 'importance', 'विशेषता', 'store of value']):
            emoji = '🌟'
        elif any(w in h_lower for w in ['कानून', 'कानूनी', 'legal', 'नियम', 'sebi', 'rbi', 'fema', 'regulatory', 'compliance', 'सावधानी']):
            emoji = '⚖️'
        elif any(w in h_lower for w in ['शुरुआत', 'beginner', 'शुरुआती', 'नया', 'newbie', 'सुझाव', 'टिप्स', 'tips', 'गाइड', 'guide']):
            emoji = '🚀'
        elif any(w in h_lower for w in ['terms', 'शब्दावली', 'formula', 'गणना', 'calculation', 'p&l', 'ट्रेडिंग शर्तें', 'symbol', 'code', 'कोड', 'संकेत']):
            emoji = '📚'
        elif any(w in h_lower for w in ['क्यों', 'why', 'सवाल', 'faq', 'प्रश्न', 'सवाल-जवाब']):
            emoji = '❓'
        elif any(w in h_lower for w in ['सारांश', 'summary', 'एक नज़र में', 'quick overview', 'संक्षेप']):
            emoji = '📋'
        elif any(w in h_lower for w in ['अंतिम परिभाषा', 'final takeaway', 'याद रखें', 'निष्कर्ष', 'conclusion', 'key takeaway', 'मूलमंत्र']):
            emoji = '🧠'
        elif current_emoji:
            emoji = current_emoji
        else:
            emoji = '📌'

        return f"### {emoji} {clean_head}"

    return re.sub(r'^###\s+(.*?)$', replace_subheading, text, flags=re.MULTILINE)

def enrich_to_premium_markdown(raw_text, topic_id, topic_title, is_standalone=False, chapter_filename=None):
    """
    Transforms any raw or weakly-formatted Markdown into an
    ultra-premium GitHub Flavored Markdown (GFM) textbook document.
    """
    body = raw_text.strip()
    
    # 1. Strip top-level H1 title (# ...) or duplicate Topic header
    body = re.sub(r'^#\s+.*?\n', '', body, flags=re.MULTILINE).strip()
    
    # Clean redundant title text right at start if matches topic title
    norm_topic_title = re.sub(r'[^\w\s]', '', topic_title).strip().lower()
    first_lines = body.split('\n', 2)
    if first_lines:
        first_clean = re.sub(r'[^\w\s]', '', first_lines[0]).strip().lower()
        if first_clean and first_clean == norm_topic_title:
            body = '\n'.join(first_lines[1:]).strip()

    # 2. Standardize heading levels: ## -> ###
    body = re.sub(r'^##\s+', '### ', body, flags=re.MULTILINE)
    body = re.sub(r'^-{10,}', '---', body, flags=re.MULTILINE)
    body = re.sub(r'```\s*text', '```text', body)

    # 3. Add Contextual Emojis to subheadings & strip numbers
    body = format_subheadings(body)

    # 4. GitHub Alert Callouts
    # Fix existing broken [!TIP] blocks where code block lost its > prefix
    def fix_broken_callout_code(m):
        callout_head = m.group(1).rstrip()
        code_block = m.group(2).strip()
        code_lines = ['> ' + l for l in code_block.split('\n')]
        return f"{callout_head}\n>\n" + '\n'.join(code_lines) + '\n'

    body = re.sub(
        r'(>\s*\[!(?:TIP|NOTE|WARNING|CAUTION|IMPORTANT)\]\s*\n(?:>[^\n]*\n)*)(```[a-z]*\n[\s\S]*?\n```)',
        fix_broken_callout_code,
        body
    )

    # Convert raw 'सरल शब्दों में' with code block into [!TIP]
    def convert_saral_code(m):
        code_block = m.group(1).strip()
        code_lines = ['> ' + l for l in code_block.split('\n')]
        return '\n> [!TIP]\n> **सरल शब्दों में:**\n>\n' + '\n'.join(code_lines) + '\n'

    body = re.sub(
        r'(?:^|\n)सरल शब्दों में:?\s*\n+(```[a-z]*\n[\s\S]*?\n```)',
        convert_saral_code,
        body
    )

    # Convert raw 'सरल शब्दों में' with text line
    body = re.sub(
        r'(?:^|\n)सरल शब्दों में:?\s+\*\*([^\n]+)\*\*',
        r'\n> [!TIP]\n> **सरल शब्दों में:** \1\n',
        body
    )
    body = re.sub(
        r'(?:^|\n)सरल शब्दों में,?\s+([^\n]+)',
        r'\n> [!TIP]\n> **सरल शब्दों में:** \1\n',
        body
    )

    # [!NOTE] for 'ध्यान दें' / 'काल्पनिक उदाहरण'
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?([धD]्यान दें:?\s+[^\n]+)',
        r'\n> [!NOTE]\n> **\1**\n',
        body
    )
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?(यह केवल समझाने के लिए काल्पनिक उदाहरण है[^\n]*)',
        r'\n> [!NOTE]\n> **\1**\n',
        body
    )
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?(यह केवल एक काल्पनिक उदाहरण है[^\n]*)',
        r'\n> [!NOTE]\n> **\1**\n',
        body
    )

    # [!WARNING] for Risk and Profit Guarantees
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?(Share खरीदने का मतलब guaranteed Profit नहीं है[^\n]*)',
        r'\n> [!WARNING]\n> **जोखिम चेतावनी (Risk Warning):** \1\n',
        body
    )
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?(Share खरीदने से Profit की guarantee नहीं होती[^\n]*)',
        r'\n> [!WARNING]\n> **जोखिम चेतावनी (Risk Warning):** \1\n',
        body
    )
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?(Share की Price बढ़ने की कोई Guarantee नहीं है[^\n]*)',
        r'\n> [!WARNING]\n> **जोखिम चेतावनी (Risk Warning):** \1\n',
        body
    )

    # [!CAUTION] for Legal / Regulatory Compliance
    caution_pattern = re.compile(
        r'(###\s+⚖️[^\n]*\n+)([^#\n][^\n]+(?:\n[^#\n][^\n]+)*)',
        re.DOTALL
    )
    def wrap_caution(m):
        header = m.group(1)
        text_block = m.group(2).strip()
        if '> [!CAUTION]' in text_block:
            return m.group(0)
        lines = text_block.split('\n')
        wrapped_lines = '\n'.join(f'> {line}' if line.strip() else '>' for line in lines)
        return f"{header}> [!CAUTION]\n> **नियामकीय और कानूनी चेतावनी (Regulatory Caution):**\n{wrapped_lines}\n\n"

    body = caution_pattern.sub(wrap_caution, body)

    # [!IMPORTANT] for Final Definition & Core Takeaways
    def wrap_final_def(m):
        head = m.group(1)
        content = m.group(2).strip().strip('*').strip()
        lines = content.split('\n')
        wrapped_lines = '\n'.join(f'> **{l}**' if l.strip() else '>' for l in lines)
        return f"{head}> [!IMPORTANT]\n> ### 🧠 मुख्य निष्कर्ष (Core Takeaway)\n{wrapped_lines}\n\n"

    body = re.sub(
        r'(###\s+🧠\s+अंतिम परिभाषा[^\n]*\n+)\*\*([^\n]+(?:\n[^\n]+)*?)\*\*',
        wrap_final_def,
        body
    )
    body = re.sub(
        r'(?:^|\n)(?:>\s*)?\*\*एक लाइन में परिभाषा:\*\*\s*([^\n]+(?:\n[^\n]+)*)',
        lambda m: '\n> [!IMPORTANT]\n> **एक लाइन में मुख्य निष्कर्ष (Key Takeaway):**\n> ' + '\n> '.join(m.group(1).strip().split('\n')) + '\n',
        body
    )

    # 5. Format Tables: Bold Headers & Strict Alignment
    def format_table(match):
        header = match.group(1)
        sep = match.group(2)
        cols = [c.strip() for c in header.split('|')[1:-1]]
        bold_cols = [f"**{c.replace('*', '').strip()}**" for c in cols]
        new_header = '| ' + ' | '.join(bold_cols) + ' |'
        new_sep = '| ' + ' | '.join([':---'] * len(cols)) + ' |'
        return f"{new_header}\n{new_sep}"

    body = re.sub(r'^(\| [^\n]+\|)\n(\|(?:\s*:?-+:?\s*\|)+)', format_table, body, flags=re.MULTILINE)

    # Convert Pandoc-style tables
    pandoc_pattern = re.compile(r'---\s*\n\s*([^\n]+)\s*\n\s*-+\s+-+\s*\n(.*?)\n\s*---', re.DOTALL)
    for p_match in pandoc_pattern.finditer(body):
        header_row = p_match.group(1).split()
        if len(header_row) >= 2:
            cols = [f"**{c.strip()}**" for c in header_row]
            rows_raw = p_match.group(2).strip().split("\n\n")
            md_table_rows = ['| ' + ' | '.join(cols) + ' |', '| ' + ' | '.join([':---'] * len(cols)) + ' |']
            for r in rows_raw:
                parts = [ln.strip() for ln in r.split("\n") if ln.strip()]
                if len(parts) >= 2:
                    mid = len(parts) // 2
                    md_table_rows.append(f"| {' '.join(parts[:mid])} | {' '.join(parts[mid:])} |")
            if len(md_table_rows) > 2:
                body = body.replace(p_match.group(0), '\n'.join(md_table_rows) + '\n')

    # Clean multiple consecutive blank lines
    body = re.sub(r'\n{3,}', '\n\n', body)

    # If standalone document (e.g. for book/topics_md/):
    if is_standalone:
        clean_t = clean_repeated_title(topic_title).replace('?', '').strip()
        header_block = [
            f"# 📌 Topic {topic_id}: {clean_t}\n\n",
            f"### 🖼️ Infographic Visual Concept\n\n",
            f"![{clean_t}](../images/topic_{topic_id}.png)\n\n",
            "---\n\n"
        ]
        footer_block = [
            "\n\n---\n\n",
            f"[📖 Read in Full Chapter](../chapters/{chapter_filename or 'Chapter_01_Chapter_1_Introduction_(परिचय).md'}) | [🏠 Master Book Index](../../README.md)\n"
        ]
        return "".join(header_block) + body + "".join(footer_block)

    return body
