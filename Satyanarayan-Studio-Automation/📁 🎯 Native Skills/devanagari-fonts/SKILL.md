---
name: devanagari-fonts
description: देवनागरी (हिंदी, मराठी, संस्कृत, नेपाली) फ़ॉन्ट्स की पूरी जानकारी। जब भी हिंदी या देवनागरी टेक्स्ट वाला डॉक्यूमेंट, वेबपेज, PDF, स्लाइड या डिज़ाइन बनाना हो, या फ़ॉन्ट चुनना/ठीक करना हो, तब इस स्किल का उपयोग करें।
---

# देवनागरी फ़ॉन्ट्स स्किल

इस स्किल में देवनागरी लिपि के लगभग सभी ज़रूरी फ़ॉन्ट्स, उनके उपयोग, CSS/Word/PDF में लगाने का तरीक़ा और आम समस्याओं के हल दिए गए हैं।

---

## 1. कब इस्तेमाल करें

- हिंदी, मराठी, संस्कृत, नेपाली, कोंकणी, मैथिली, बोडो, डोगरी का टेक्स्ट हो
- वेबसाइट, ऐप, PDF, Word, PowerPoint या पोस्टर में देवनागरी दिखानी हो
- "बॉक्स" (□) या टूटे अक्षर दिख रहे हों
- Hindi + English मिला हुआ (मिक्स्ड) टेक्स्ट हो

---

## 2. बहुत ज़रूरी नियम

1. हमेशा **Unicode** देवनागरी लिखें (U+0900 से U+097F), पुराने ASCII-आधारित फ़ॉन्ट (Kruti Dev, Chanakya) में नहीं।
2. ऐसा फ़ॉन्ट चुनें जिसमें **देवनागरी glyphs** हों। हर फ़ॉन्ट में नहीं होते।
3. हमेशा **fallback फ़ॉन्ट** दें, ताकि अक्षर कभी ग़ायब न हों।
4. लाइन-हाइट कम से कम **1.5 से 1.7** रखें। मात्राएँ ऊपर-नीचे कटती हैं।
5. `letter-spacing` देवनागरी में **0** रखें, वरना जुड़ाक्षर टूट जाते हैं।
6. टेक्स्ट को **UTF-8** में सेव करें।
7. देवनागरी में **italic** और **ज़्यादा bold** का इस्तेमाल सोच-समझकर करें। कई फ़ॉन्ट में असली italic नहीं होता।
8. छोटे साइज़ (12px से कम) पर पढ़ना मुश्किल होता है। बॉडी टेक्स्ट 16px+ रखें।

---

## 3. Unicode रेंज

| रेंज | नाम |
|---|---|
| U+0900 – U+097F | Devanagari |
| U+A8E0 – U+A8FF | Devanagari Extended |
| U+1CD0 – U+1CFF | Vedic Extensions |
| U+0964, U+0965 | दंड (।) और दोहरा दंड (॥) |
| U+0966 – U+096F | देवनागरी अंक (०१२३४५६७८९) |

CSS `unicode-range` के लिए: `U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+20A8, U+20B9, U+25CC, U+A830-A839, U+A8E0-A8FF`

---

## 4. Google Fonts के देवनागरी फ़ॉन्ट्स

### 4.1 Sans-serif (बॉडी टेक्स्ट और UI के लिए)

| फ़ॉन्ट | विशेषता |
|---|---|
| **Noto Sans Devanagari** | सबसे भरोसेमंद, कई weights, हर जगह चलता है |
| **Hind** | साफ़-सुथरा, स्क्रीन के लिए बहुत अच्छा |
| **Mukta** | आधुनिक, पढ़ने में आसान, कई weights |
| **Poppins** | अंग्रेज़ी + देवनागरी, स्टार्टअप/UI के लिए लोकप्रिय |
| **Baloo 2** | गोल, दोस्ताना, बच्चों/कैज़ुअल डिज़ाइन के लिए |
| **Khand** | संकरा, हेडिंग के लिए |
| **Rajdhani** | तकनीकी/टेक लुक |
| **Teko** | संकरा, पोस्टर/हेडलाइन |
| **Palanquin** | संतुलित, मॉडर्न |
| **Palanquin Dark** | ज़्यादा मोटा रूप, हेडिंग के लिए |
| **Yantramanav** | Roboto जैसा लुक, देवनागरी के साथ |
| **Biryani** | मोटा, ध्यान खींचने वाला |
| **Cambay** | साफ़ और सरल |
| **Sarala** | हल्का और सरल |
| **Pragati Narrow** | संकरा, जगह बचाता है |
| **Laila** | सजावटी-सा लेकिन पठनीय |
| **Jaldi** | कॉम्पैक्ट, बॉडी के लिए |
| **Amiko** | मध्यम, सुंदर |
| **Kadwa** | मज़बूत, हेडिंग के लिए |
| **Sarpanch** | भारी, पोस्टर के लिए |
| **Sahitya** | साहित्यिक/किताबी लुक |
| **Dekko** | हस्तलिखित-सा सरल |
| **Gotu** | सरल और हल्का |
| **Asar** | आधुनिक सेरिफ़-जैसा |
| **Arya** | पारंपरिक लुक |

### 4.2 Serif (किताब, लेख, औपचारिक डॉक्यूमेंट)

| फ़ॉन्ट | विशेषता |
|---|---|
| **Noto Serif Devanagari** | लंबे लेख और किताबों के लिए श्रेष्ठ |
| **Tiro Devanagari Hindi** | सुंदर, पारंपरिक, प्रिंट-जैसा |
| **Tiro Devanagari Marathi** | मराठी के अनुसार ढला रूप |
| **Tiro Devanagari Sanskrit** | संस्कृत के लिए |
| **Martel** | मज़बूत सेरिफ़, पुस्तक जैसा |
| **Martel Sans** | Martel का सैन्स रूप |
| **Eczar** | आधुनिक सेरिफ़, हेडिंग |
| **Rozha One** | बहुत मोटा, शीर्षक के लिए |
| **Glegoo** | स्लैब सेरिफ़ |
| **Halant** | सुंदर, पुस्तक/संपादकीय लुक |
| **Karma** | साफ़ सेरिफ़ |
| **Inknut Antiqua** | पुराना, शाही लुक |
| **Vesper Libre** | क्लासिक पुस्तक लुक |
| **Rhodium Libre** | लंबे टेक्स्ट के लिए |
| **Kurale** | सजावटी सेरिफ़ |
| **Amita** | कैलिग्राफ़ी जैसा |
| **Sura** | पारंपरिक |
| **Yatra One** | मोटा, पोस्टर/सजावटी |
| **Modak** | बहुत मोटा, मज़ेदार हेडलाइन |

### 4.3 हस्तलिखित / कैलिग्राफ़ी

| फ़ॉन्ट | विशेषता |
|---|---|
| **Kalam** | हाथ से लिखा, नोट्स और कार्ड के लिए सबसे लोकप्रिय |
| **Amita** | कलात्मक |
| **Sumana** | पारंपरिक लेखन शैली |
| **Sunshiney / Kalam Light** | हल्का हस्तलिखित |

### 4.4 डिस्प्ले (सिर्फ़ शीर्षक, बड़े साइज़ पर)

Modak, Rozha One, Yatra One, Sarpanch, Teko, Khand, Baloo 2 (ExtraBold), Poppins (Black)

---

## 5. सिस्टम (पहले से मौजूद) फ़ॉन्ट्स

| प्लेटफ़ॉर्म | फ़ॉन्ट |
|---|---|
| Windows | **Nirmala UI**, Mangal, Kokila, Aparajita, Utsaah, Sanskrit Text |
| macOS / iOS | **Devanagari Sangam MN**, Kohinoor Devanagari, ITF Devanagari, Devanagari MT |
| Android | **Noto Sans Devanagari**, Droid Sans Devanagari |
| Linux | **Lohit Devanagari**, Noto Sans Devanagari, Gargi, Samanata, Sarai |

---

## 6. Microsoft Office / LibreOffice में

- Word: टेक्स्ट चुनें, फ़ॉन्ट में **Mangal**, **Nirmala UI**, **Kokila** या डाउनलोड किया हुआ **Noto Sans Devanagari** चुनें
- हिंदी टाइपिंग: Windows में `Win + Space` से भाषा बदलें (Hindi Phonetic / Hindi Traditional)
- Word में अंग्रेज़ी और हिंदी के लिए अलग फ़ॉन्ट सेट करना हो तो: Font डायलॉग > **Latin text font** और **Complex scripts font** अलग रखें
- डॉक्यूमेंट को PDF बनाते समय **"Embed fonts"** चालू रखें

---

## 7. वेबसाइट (HTML/CSS)

### 7.1 Google Fonts से लगाना

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;500;700&family=Poppins:wght@400;600&display=swap" rel="stylesheet">
```

```css
body {
  font-family: "Poppins", "Noto Sans Devanagari", "Nirmala UI", "Mangal", sans-serif;
  line-height: 1.7;
  letter-spacing: 0;
  font-size: 16px;
}

h1, h2, h3 {
  font-family: "Khand", "Noto Sans Devanagari", sans-serif;
  line-height: 1.4;
}

.kitab {
  font-family: "Noto Serif Devanagari", "Tiro Devanagari Hindi", serif;
}

.haath-ka-likha {
  font-family: "Kalam", cursive;
}
```

### 7.2 Hindi + English मिक्स

अंग्रेज़ी वाला फ़ॉन्ट **पहले** रखें, देवनागरी वाला **बाद** में। ब्राउज़र हर अक्षर के लिए सही फ़ॉन्ट ख़ुद उठा लेता है।

```css
font-family: "Inter", "Noto Sans Devanagari", sans-serif;
```

### 7.3 भाषा टैग

```html
<html lang="hi">
```
मराठी के लिए `lang="mr"`, संस्कृत `lang="sa"`, नेपाली `lang="ne"`।

### 7.4 ख़ुद होस्ट करना (@font-face)

```css
@font-face {
  font-family: "NotoDeva";
  src: url("/fonts/NotoSansDevanagari-Regular.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
  unicode-range: U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+25CC, U+A8E0-A8FF;
}
```

### 7.5 Tailwind

```js
// tailwind.config.js
fontFamily: {
  hindi: ['"Noto Sans Devanagari"', '"Mukta"', 'sans-serif'],
}
```

---

## 8. PDF में देवनागरी (Python)

- **ReportLab**: TTF फ़ॉन्ट रजिस्टर करें, लेकिन जुड़ाक्षर/मात्राएँ ठीक से नहीं बनतीं। बेहतर तरीक़ा है पहले HTML बनाना, फिर PDF में बदलना
- **WeasyPrint / Chromium (Playwright)**: HTML > PDF में shaping (HarfBuzz) अपने आप सही होती है। **यही सबसे भरोसेमंद है**
- **fpdf2**: `text_shaping=True` चालू करें
- **Matplotlib**: `plt.rcParams['font.family'] = 'Noto Sans Devanagari'`

```python
# fpdf2 उदाहरण
from fpdf import FPDF
pdf = FPDF()
pdf.add_page()
pdf.add_font("Deva", "", "NotoSansDevanagari-Regular.ttf")
pdf.set_font("Deva", size=16)
pdf.set_text_shaping(True)
pdf.cell(0, 12, "नमस्ते दुनिया")
pdf.output("out.pdf")
```

---

## 9. Canva, Figma, PowerPoint, मोबाइल ऐप

- **Canva**: Fonts में "Hindi" फ़िल्टर लगाएँ। Hind, Mukta, Kalam, Poppins, Baloo 2 उपलब्ध हैं
- **Figma**: Google Fonts बिल्ट-इन हैं, "Noto Sans Devanagari" खोजें
- **PowerPoint**: Mangal/Nirmala UI, या Noto फ़ॉन्ट इंस्टॉल करके चुनें
- **Android (Flutter)**: `google_fonts` पैकेज में `GoogleFonts.hind()`, `GoogleFonts.notoSansDevanagari()`
- **React Native**: फ़ॉन्ट को assets में जोड़ें और `fontFamily` में नाम दें

---

## 10. पुराने (Legacy) फ़ॉन्ट और उनका रूपांतरण

| फ़ॉन्ट | समस्या |
|---|---|
| Kruti Dev 010 | Unicode नहीं है, कॉपी करने पर अजीब अक्षर आते हैं |
| Chanakya | वही समस्या |
| DevLys, Shusha | सरकारी/पुराने टाइपिंग वाले |

**हल:** इन्हें Unicode में बदलें (Kruti Dev to Unicode converter), फिर Noto/Mangal जैसा Unicode फ़ॉन्ट लगाएँ।

---

## 11. आम समस्याएँ और समाधान

| समस्या | कारण | हल |
|---|---|---|
| □□□ (डिब्बे) दिखना | फ़ॉन्ट में देवनागरी glyph नहीं | Noto Sans Devanagari या Mangal लगाएँ |
| मात्राएँ कट रही हैं | line-height कम | 1.6 से 1.8 करें |
| जुड़ाक्षर टूटे (क् ष = क्ष नहीं बन रहा) | shaping इंजन नहीं / letter-spacing | `letter-spacing: 0`, आधुनिक ब्राउज़र/HarfBuzz |
| ◌ का डॉटेड-सर्कल दिखना | ग़लत Unicode क्रम | टेक्स्ट सही क्रम में दोबारा टाइप करें |
| PDF में हिंदी ग़ायब | फ़ॉन्ट एम्बेड नहीं | Embed fonts चालू करें |
| अंग्रेज़ी बदसूरत दिख रही | देवनागरी फ़ॉन्ट आगे रखा है | Latin फ़ॉन्ट पहले रखें |
| बोल्ड बहुत मोटा | synthetic bold | असली bold वाला weight चुनें (700) |
| अंक अलग दिख रहे | देवनागरी बनाम अंग्रेज़ी अंक | `font-variant-numeric` या दोनों में से एक रखें |

---

## 12. सही फ़ॉन्ट चुनने की गाइड

| काम | सुझाव |
|---|---|
| वेबसाइट की बॉडी | Noto Sans Devanagari, Hind, Mukta |
| आधुनिक UI / ऐप | Poppins, Mukta, Hind |
| किताब / लंबा लेख | Noto Serif Devanagari, Tiro Devanagari Hindi |
| अख़बार / संपादकीय | Martel, Eczar, Halant |
| शादी / कार्ड | Amita, Kalam, Tiro Devanagari |
| बच्चों का कंटेंट | Baloo 2, Kalam |
| पोस्टर / बैनर | Teko, Khand, Rozha One, Sarpanch, Modak |
| सरकारी / औपचारिक | Mangal, Nirmala UI, Noto Sans Devanagari |
| संस्कृत / वैदिक | Tiro Devanagari Sanskrit, Noto Serif Devanagari, Siddhanta |
| टेक / डैशबोर्ड | Rajdhani, Yantramanav |
| हाथ से लिखा नोट | Kalam |

---

## 13. जाँच-सूची (Checklist)

- [ ] फ़ॉन्ट में देवनागरी glyphs हैं
- [ ] Unicode टेक्स्ट है, Kruti Dev नहीं
- [ ] fallback फ़ॉन्ट की सूची दी है
- [ ] line-height 1.5+ है
- [ ] letter-spacing 0 है
- [ ] `lang` एट्रिब्यूट सही है
- [ ] फ़ाइल UTF-8 में सेव है
- [ ] PDF में फ़ॉन्ट embed हैं
- [ ] अंग्रेज़ी + हिंदी मिक्स टेक्स्ट अलग-अलग फ़ॉन्ट से ठीक दिख रहा है
- [ ] छोटे स्क्रीन (मोबाइल) पर पढ़ने लायक़ साइज़ है
- [ ] असली bold/regular weights लोड किए हैं
- [ ] लाइसेंस जाँचा (Google Fonts सब OFL/Apache हैं, मुफ़्त और व्यावसायिक उपयोग के लिए ठीक)

---

## 14. लाइसेंस

Google Fonts के लगभग सभी देवनागरी फ़ॉन्ट **SIL Open Font License (OFL)** या **Apache 2.0** में हैं, यानी मुफ़्त, व्यावसायिक उपयोग और एम्बेडिंग की अनुमति के साथ। Mangal, Nirmala UI जैसे सिस्टम फ़ॉन्ट Microsoft के हैं और केवल Windows/Office के लाइसेंस के तहत इस्तेमाल होते हैं।

डाउनलोड: https://fonts.google.com (Language फ़िल्टर में **Devanagari** चुनें)

---

## 15. स्किल का इस्तेमाल करते समय Claude के लिए निर्देश

1. पहले पूछें या पहचानें: किस माध्यम में फ़ॉन्ट चाहिए (वेब, PDF, Word, डिज़ाइन)
2. ऊपर की तालिका से उपयुक्त फ़ॉन्ट चुनें और हमेशा fallback सूची दें
3. Hindi + English मिक्स हो तो Latin फ़ॉन्ट पहले, देवनागरी बाद में रखें
4. PDF बनाते समय HTML > PDF (Chromium/WeasyPrint) रास्ता प्राथमिकता से लें
5. नेटवर्क बंद हो तो फ़ॉन्ट डाउनलोड न करें। सिस्टम में मौजूद फ़ॉन्ट देखें (`fc-list :lang=hi`) और वही इस्तेमाल करें
6. बॉक्स/टूटे अक्षर दिखें तो सेक्शन 11 की समस्या-तालिका देखें
7. आउटपुट देने से पहले सेक्शन 13 की चेकलिस्ट से जाँच करें
