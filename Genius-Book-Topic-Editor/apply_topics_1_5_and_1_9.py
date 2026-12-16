import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

chap_file = r'D:\Antigravity - Agent\Genius_Book_Topic_Editor\book\chapters\Chapter_01_Chapter_1_Introduction_(परिचय).md'
t15_file = r'D:\Antigravity - Agent\Genius_Book_Topic_Editor\book\topics_md\Topic_01_05_लोग_Share_क्यों_खरीदते_और_बेचते_हैं.md'
t19_file = r'D:\Antigravity - Agent\Genius_Book_Topic_Editor\book\topics_md\Topic_01_09_Forex_Trading_क्या_है.md'

with open(chap_file, 'r', encoding='utf-8') as f:
    chap_text = f.read()

with open(t15_file, 'r', encoding='utf-8') as f:
    t15_raw = f.read()

with open(t19_file, 'r', encoding='utf-8') as f:
    t19_raw = f.read()

# ==========================================
# 1. FORMAT TOPIC 1.5
# ==========================================
t15_body = re.sub(r'^#\s+लोग\s+Share\s+क्यों\s+खरीदते\s+और\s+बेचते\s+हैं\?.*?\n', '', t15_raw, flags=re.MULTILINE).strip()
t15_body = re.sub(r'^###\s+', '#### ', t15_body, flags=re.MULTILINE)
t15_body = re.sub(r'^##\s+', '### ', t15_body, flags=re.MULTILINE)
t15_body = re.sub(r'^-{10,}', '---', t15_body, flags=re.MULTILINE)

# Tip callout for सरल शब्दों में
t15_body = t15_body.replace(
    'सरल शब्दों में:\n\n``` text\nShare खरीदना = Company में Ownership का हिस्सा लेना\n```',
    '> [!TIP]\n> **सरल शब्दों में:**\n> ```text\n> Share खरीदना = Company में Ownership का हिस्सा लेना\n> ```'
)

# Warning for Profit guarantee
old_warn_15 = 'Share खरीदने से Profit की guarantee नहीं होती। Company और Market की\nperformance के अनुसार Share की Price बढ़ भी सकती है और घट भी सकती है।'
new_warn_15 = '> [!WARNING]\n> **जोखिम चेतावनी:** Share खरीदने से Profit की guarantee नहीं होती। Company और Market की performance के अनुसार Share की Price बढ़ भी सकती है और घट भी सकती है।'
t15_body = t15_body.replace(old_warn_15, new_warn_15)

# Convert Pandoc-style table in Section 8 to GitHub Markdown table
pandoc_table_pattern = re.compile(r'---\s*\n\s*Investor\s+Trader\s*\n\s*-+\s+-+\s*\n(.*?)\n\s*---', re.DOTALL)
def convert_t15_table(m):
    return '''| **Investor (दीर्घकालिक निवेशक)** | **Trader (अल्पकालिक ट्रेडर)** |
| :--- | :--- |
| अक्सर **Long-term Goals** (भविष्य के लक्ष्यों) पर ध्यान देता है | अक्सर **Short-term या Medium-term Price Movement** पर ध्यान देता है |
| Company की Growth और Financial Performance का विश्लेषण करता है | Price Action, Technical Trend और Market Structure देखता है |
| Shares को महीनों या वर्षों तक Hold कर सकता है | अपेक्षाकृत जल्दी Entry और Exit कर मुनाफा निकालने का प्रयास करता है |
| Dividend और Capital Gain दोनों आय के महत्वपूर्ण साधन हो सकते हैं | Price Movement से त्वरित Profit कमाने पर अधिक ध्यान होता है |'''

t15_body = pandoc_table_pattern.sub(convert_t15_table, t15_body)

# One line summary callout
old_summary_15 = '''``` text
लोग Shares खरीदते हैं Ownership और संभावित Return के लिए,
और Shares बेचते हैं Profit Realize करने, Risk कम करने,
पैसा दूसरी जगह लगाने या अपनी Financial जरूरतें पूरी करने के लिए।
```'''
new_summary_15 = '''> [!TIP]
> **एक लाइन में याद रखें 🧠:**
> ```text
> लोग Shares खरीदते हैं Ownership और संभावित Return के लिए,
> और Shares बेचते हैं Profit Realize करने, Risk कम करने,
> पैसा दूसरी जगह लगाने या अपनी Financial जरूरतें पूरी करने के लिए।
> ```'''
t15_body = t15_body.replace(old_summary_15, new_summary_15)

topic_15_block = f"""## 📌 1.5. लोग Share क्यों खरीदते और बेचते हैं?

> 💡 *Concept Hint: फायदे की उम्मीद*

### 🖼️ Infographic Visual Concept

![लोग Share क्यों खरीदते और बेचते हैं?](../images/topic_1.5.png)

{t15_body}

[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)
"""

# ==========================================
# 2. FORMAT TOPIC 1.9
# ==========================================
t19_body = re.sub(r'^#\s+Forex\s+Trading\s+क्या\s+है\?.*?\n', '', t19_raw, flags=re.MULTILINE).strip()
t19_body = re.sub(r'^###\s+', '#### ', t19_body, flags=re.MULTILINE)
t19_body = re.sub(r'^##\s+', '### ', t19_body, flags=re.MULTILINE)
t19_body = re.sub(r'^-{10,}', '---', t19_body, flags=re.MULTILINE)

# Tip callout for सरल शब्दों में
old_tip_19 = "सरल शब्दों में: **Forex Trading में Currency Pair की कीमत में होने वाले बदलाव से Profit कमाने की कोशिश की जाती है।** लेकिन कीमत उल्टी दिशा में जाने पर Loss भी हो सकता है।"
new_tip_19 = "> [!TIP]\n> **सरल शब्दों में:**\n> **Forex Trading में Currency Pair की कीमत में होने वाले बदलाव से Profit कमाने की कोशिश की जाती है।** लेकिन कीमत उल्टी दिशा में जाने पर Loss भी हो सकता है।"
t19_body = t19_body.replace(old_tip_19, new_tip_19)

# Note on hypothetical example
old_note_19 = "> यह केवल समझाने के लिए काल्पनिक उदाहरण है, मौजूदा Exchange Rate नहीं।"
new_note_19 = "> [!NOTE]\n> **ध्यान दें:** यह केवल समझाने के लिए एक काल्पनिक उदाहरण है, मौजूदा वास्तविक Live Exchange Rate नहीं।"
t19_body = t19_body.replace(old_note_19, new_note_19)

# Currency Pairs Table with bold headers
t19_body = t19_body.replace(
    "| Currency Pair | अर्थ |\n|---|---|",
    "| **Currency Pair (करेंसी जोड़ा)** | **अर्थ (Meaning / Base बनाम Quote)** |\n| :--- | :--- |"
)

# Terms Table with bold headers
t19_body = t19_body.replace(
    "| Term | आसान अर्थ |\n|---|---|",
    "| **Term (पारिभाषिक शब्द)** | **आसान अर्थ (Simple Definition & Concept)** |\n| :--- | :--- |"
)

# Currency Exchange vs Forex Trading Table with bold headers
t19_body = t19_body.replace(
    "| Currency Exchange | Forex Trading |\n|---|---|",
    "| **Currency Exchange (करेंसी बदलना)** | **Forex Trading (करेंसी ट्रेडिंग)** |\n| :--- | :--- |"
)

# Callout for India regulatory warning (Section 12)
old_india_12 = """भारत में Forex Trading के नियम इस बात पर निर्भर करते हैं कि कौन-सा instrument, exchange, intermediary और trading arrangement इस्तेमाल किया जा रहा है। विदेशी online platforms पर उपलब्ध हर product को अपने-आप वैध या अधिकृत नहीं मानना चाहिए।

Trading शुरू करने से पहले RBI और SEBI की आधिकारिक जानकारी तथा लागू नियम जाँचें। केवल विज्ञापन, social media post या Broker के दावे के आधार पर किसी platform को वैध न मानें।"""

new_india_12 = """> [!CAUTION]
> **नियामकीय चेतावनी (Regulatory & Legal Compliance in India):**
> भारत में Forex Trading के नियम इस बात पर निर्भर करते हैं कि कौन-सा instrument, exchange, intermediary और trading arrangement इस्तेमाल किया जा रहा है। विदेशी online platforms पर उपलब्ध हर product को अपने-आप वैध या अधिकृत नहीं मानना चाहिए।
>
> Trading शुरू करने से पहले **RBI और SEBI** की आधिकारिक गाइडलाइंस तथा लागू नियम अवश्य जाँचें। केवल विज्ञापन, social media post या गैर-अधिकृत Broker के दावों के आधार पर किसी platform पर trade न करें।"""

t19_body = t19_body.replace(old_india_12, new_india_12)

# Important callout for Summary
old_summary_19 = """### 15. एक नज़र में सारांश

- Forex का अर्थ Foreign Exchange है।
- Forex Trading में Currency Pairs की कीमतों में होने वाले बदलाव पर trade किया जाता है।
- पहली Currency Base Currency और दूसरी Quote Currency होती है।
- Buy तब किया जा सकता है जब कीमत बढ़ने की उम्मीद हो; Sell तब जब कीमत घटने की उम्मीद हो।
- Profit निश्चित नहीं है और Loss संभव है।
- Leverage जोखिम बढ़ा सकता है।
- Trading से पहले नियम, Broker, लागत और Risk Management समझना जरूरी है।"""

new_summary_19 = """### 15. एक नज़र में सारांश 📊

> [!IMPORTANT]
> - **Forex:** Foreign Exchange (अंतरराष्ट्रीय मुद्रा विनिमय)।
> - **Trading Mechanism:** Currency Pairs की कीमतों में होने वाले उतार-चढ़ाव पर ट्रेड करना।
> - **Structure:** पहली Currency Base Currency और दूसरी Quote Currency कहलाती है।
> - **Execution:** Buy तब किया जाता है जब भाव बढ़ने का अनुमान हो; Sell तब जब भाव गिरने का अनुमान हो।
> - **Risk Factor:** Profit निश्चित नहीं होता और Loss का जोखिम हमेशा रहता है।
> - **Leverage Alert:** Leverage से संभावित मुनाफ़े के साथ-साथ नुकसान का जोखिम भी कई गुना बढ़ जाता है।
> - **Best Practice:** ट्रेडिंग से पूर्व नियम, अधिकृत Broker, स्प्रेड/कमीशन लागत और Risk Management समझना अनिवार्य है।"""

t19_body = t19_body.replace(old_summary_19, new_summary_19)

# Final Definition Callout
old_final_def = """### अंतिम परिभाषा

**Forex Trading वह प्रक्रिया है जिसमें Trader Currency Pairs की कीमतों में होने वाले बदलाव का अनुमान लगाकर Buy या Sell करता है। इसका उद्देश्य Profit कमाना हो सकता है, लेकिन Market Risk, Trading Costs और Leverage के कारण Loss भी हो सकता है।**"""

new_final_def = """### 🧠 अंतिम परिभाषा (Core Takeaway)

> [!TIP]
> **Forex Trading वह प्रक्रिया है जिसमें Trader Currency Pairs की कीमतों में होने वाले बदलाव का अनुमान लगाकर Buy या Sell करता है। इसका उद्देश्य Profit कमाना हो सकता है, लेकिन Market Risk, Trading Costs और Leverage के कारण Loss भी हो सकता है।**"""

t19_body = t19_body.replace(old_final_def, new_final_def)

topic_19_block = f"""## 📌 1.9. Forex Trading क्या है?

> 💡 *Concept Hint: जैसे एक देश की करेंसी देकर दूसरे देश की करेंसी खरीदना*

### 🖼️ Infographic Visual Concept

![Forex Trading क्या है?](../images/topic_1.9.png)

{t19_body}

[⬆️ Top of Chapter](#-chapter-contents) | [🏠 Book Index](../README.md)
"""

# ==========================================
# 3. REPLACE IN CHAPTER 1
# ==========================================
# Locate 1.5
pos_15 = chap_text.find('## 📌 1.5. लोग Share क्यों खरीदते और बेचते हैं?')
pos_16 = chap_text.find('## 📌 1.6. Broker क्या होता है और इसकी क्या जरूरत है?')

if pos_15 == -1 or pos_16 == -1:
    print('ERROR: Could not locate 1.5 or 1.6 in Chapter 1!')
    sys.exit(1)

# First replace 1.5
chap_text = chap_text[:pos_15] + topic_15_block + "\n---\n\n" + chap_text[pos_16:]

# Locate 1.9
pos_19 = chap_text.find('## 📌 1.9. Forex Trading क्या है?')
pos_110 = chap_text.find('## 📌 1.10. Forex Market कैसे काम करता है?')

if pos_19 == -1 or pos_110 == -1:
    print('ERROR: Could not locate 1.9 or 1.10 in Chapter 1!')
    sys.exit(1)

# Replace 1.9
chap_text = chap_text[:pos_19] + topic_19_block + "\n---\n\n" + chap_text[pos_110:]

with open(chap_file, 'w', encoding='utf-8') as f:
    f.write(chap_text)

print('SUCCESS: Topics 1.5 and 1.9 formatted and updated in Chapter 1!')
