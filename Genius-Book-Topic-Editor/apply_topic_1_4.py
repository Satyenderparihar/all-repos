import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

chap_file = r'D:\Antigravity - Agent\Genius_Book_Topic_Editor\book\chapters\Chapter_01_Chapter_1_Introduction_(परिचय).md'
user_file = r'D:\Antigravity - Agent\Genius_Book_Topic_Editor\book\topics_md\Topic_01_04_Share_क्या_होता_है.md'

with open(chap_file, 'r', encoding='utf-8') as f:
    chap_text = f.read()

with open(user_file, 'r', encoding='utf-8') as f:
    user_text = f.read()

# 1. Transform user_text into chapter topic format
# Remove top level title # Share क्या होता है?
body = re.sub(r'^#\s+Share\s+क्या\s+होता\s+है\?.*?\n', '', user_text, flags=re.MULTILINE).strip()

# Change ### to ####
body = re.sub(r'^###\s+', '#### ', body, flags=re.MULTILINE)

# Change ## to ###
body = re.sub(r'^##\s+', '### ', body, flags=re.MULTILINE)

# Standardize horizontal rules
body = re.sub(r'^-{10,}', '---', body, flags=re.MULTILINE)

# Add GitHub callouts
# Tip for सरल शब्दों में
body = body.replace(
    'सरल शब्दों में:\n\n``` text\nShare = Company में Ownership का छोटा हिस्सा\n```',
    '> [!TIP]\n> **सरल शब्दों में:**\n> ```text\n> Share = Company में Ownership का छोटा हिस्सा\n> ```'
)

# Note for ध्यान दें
old_note = (
    "ध्यान दें: यह केवल समझाने के लिए एक सरल उदाहरण है। वास्तविक Share Price, Company\n"
    "की Value को कुल Shares से भाग देने जितनी सरल नहीं होती; Issue Price और Market\n"
    "Price अलग हो सकती हैं।"
)
new_note = (
    "> [!NOTE]\n"
    "> **ध्यान दें:** यह केवल समझाने के लिए एक सरल उदाहरण है। वास्तविक Share Price, Company "
    "की Value को कुल Shares से भाग देने जितनी सरल नहीं होती; Issue Price और Market Price अलग हो सकती हैं।"
)
body = body.replace(old_note, new_note)

# Warning for Guaranteed Profit
old_warning = "इसलिए Share खरीदने का मतलब guaranteed Profit नहीं है।"
new_warning = (
    "> [!WARNING]\n"
    "> **जोखिम चेतावनी (Risk Warning):** Share खरीदने का मतलब guaranteed Profit नहीं है। Market में उतार-चढ़ाव (volatility) का Risk हमेशा बना रहता है।"
)
body = body.replace(old_warning, new_warning)

# Note for Dividend
old_div = (
    "यह राशि घोषित Dividend और applicable conditions के अनुसार मिल सकती है। हर\n"
    "Company Dividend दे, यह जरूरी नहीं है।"
)
new_div = (
    "> [!NOTE]\n"
    "> यह राशि Company द्वारा घोषित Dividend और applicable regulatory conditions के अनुसार मिल सकती है। हर Company Dividend दे, यह जरूरी नहीं है।"
)
body = body.replace(old_div, new_div)

# Note for Rights
old_rights = (
    "Shareholder के actual rights, voting rights और अन्य entitlements Company के\n"
    "share class और लागू नियमों पर निर्भर करते हैं।"
)
new_rights = (
    "> [!NOTE]\n"
    "> Shareholder के actual rights, voting rights और अन्य entitlements Company के share class और लागू नियमों पर निर्भर करते हैं।"
)
body = body.replace(old_rights, new_rights)

# Important for Unrealized Gain
old_gain = (
    "यह gain तब तक realized नहीं माना जाएगा जब तक आप Shares बेच नहीं देते। Actual\n"
    "net return में brokerage, taxes और अन्य applicable charges भी हो सकते हैं।"
)
new_gain = (
    "> [!IMPORTANT]\n"
    "> यह gain तब तक **Unrealized Gain (Paper Profit)** कहलाता है जब तक आप Shares बेच नहीं देते। Actual net return में brokerage, taxes और अन्य applicable charges भी शामिल होते हैं।"
)
body = body.replace(old_gain, new_gain)

# Important for One line summary
old_summary = (
    "``` text\nShare = किसी Company की Ownership का एक छोटा हिस्सा\n```\n\n"
    "``` text\nShareholder = वह व्यक्ति या संस्था जिसके पास Company के Shares हैं\n```"
)
new_summary = (
    "> [!TIP]\n"
    "> - **Share:** किसी Company की Ownership का एक छोटा हिस्सा\n"
    "> - **Shareholder:** वह व्यक्ति या संस्था जिसके पास Company के Shares हैं"
)
body = body.replace(old_summary, new_summary)

# Topic 1.4 full block
topic_14_block = f"""## 📌 1.4. Share क्या होता है?

> 💡 *Concept Hint: Pizza के टुकड़ों से समझें - एक कंपनी के हिस्से*

### 🖼️ Infographic Visual Concept

![Share क्या होता है?](../images/topic_1.4.png)

{body}

[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)
"""

# Topic 1.5 clean block
topic_15_block = """## 📌 1.5. लोग Share क्यों खरीदते और बेचते हैं?

> 💡 *Concept Hint: फायदे की उम्मीद*

### 🖼️ Infographic Visual Concept

![लोग Share क्यों खरीदते और बेचते हैं?](../images/topic_1.5.png)

> 📝 *[इस टॉपिक की व्याख्या और फ़ॉर्मेटिंग अभी ड्राफ़्ट चरण में है / Explanation in draft phase]*

[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)
"""

# Now replace in chap_text
pos_14 = chap_text.find('## 📌 1.4. Share क्या होता है?')
pos_16 = chap_text.find('## 📌 1.6. Broker क्या होता है और इसकी क्या जरूरत है?')

if pos_14 == -1 or pos_16 == -1:
    print('ERROR: Could not find markers!')
    sys.exit(1)

new_middle = topic_14_block + "\n---\n\n" + topic_15_block + "\n---\n\n"
updated_chap = chap_text[:pos_14] + new_middle + chap_text[pos_16:]

with open(chap_file, 'w', encoding='utf-8') as f:
    f.write(updated_chap)

print("SUCCESS: Chapter 1 updated!")
