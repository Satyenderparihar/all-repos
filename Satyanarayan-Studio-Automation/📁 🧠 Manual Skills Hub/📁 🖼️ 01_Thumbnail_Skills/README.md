# 🖼️ MASTER THUMBNAIL & PACKAGING SUITE

> 📱 **Phone Access Path**: `/storage/emulated/0/Satyanarayan_Studio/00_Manual_Skills_Hub/01_Thumbnail_Skills/`  
> 📌 **Strict Isolation Rule**: इस फोल्डर के टूल्स केवल और केवल **थंबनेल, रील कवर्स, A/B टेस्टिंग और CTR ऑप्टिमाइजेशन** के लिए इस्तेमाल होंगे। वीडियो प्रोडक्शन में इनका कोई मिश्रण नहीं होगा।

---

## 🗂️ 12 Categorized Modular Tools & Their Exact Uses

### 1. 📁 `01_Master_16x9_Thumbnail_Engine/`
- **मुख्य स्क्रिप्ट**: `thumbnail.py` (सपोर्टिंग: `cv2_shim.py`, `subject_mask.py`, `fonts/`)
- **काम (Use)**: 
  - 3840x2160 (4K Master) YouTube थंबनेल जनरेट करना।
  - **Modern Highlight Box**: हीरो पंच वर्ड को सॉलिड इलेक्ट्रिक येलो राउंडेड बॉक्स में ब्लैक बोल्ड टेक्स्ट के साथ रेंडर करना (MrBeast स्टाइल)।
  - **Behind-Subject Glow**: सब्जेक्ट के सिर के पीछे 3D ग्लोइंग टेक्स्ट।
  - YouTube के 2 MB साइज लिमिट के तहत ऑटो-कंप्रेस्ड 4K JPG एक्सपोर्ट करना।

### 2. 📁 `02_Master_9x16_Reel_Shorts_Cover/`
- **मुख्य स्क्रिप्ट**: `reel_cover.py`, `reel_helpers.py`
- **काम (Use)**: 
  - Instagram Reels और YouTube Shorts के लिए 9:16 वर्टिकल कवर आर्ट जनरेट करना।
  - कमर तक का वेस्ट-क्रॉप (Waist Crop) + सिनेमैटिक बैकग्राउंड ब्लर + हाथ में ग्लोइंग प्रॉप।
  - मोबाइल सेफ ज़ोन: इंस्टाग्राम और शॉर्ट्स के लाइक/कमेंट और कैप्शन बार से टेक्स्ट को सुरक्षित रखना।

### 3. 📁 `03_TextCraft_and_Typography/`
- **मुख्य स्क्रिप्ट**: `textcraft.py`, `text_variants.py`
- **शामिल फोंट्स**: Poppins Bold, Mukta ExtraBold (हिंदी), Anton Regular, Hind Bold, Bebas Neue।
- **काम (Use)**: 
  - 12 Laws of Clickable Text के अनुसार 0-4 शब्दों की हाई-कंट्रास्ट हेडलाइन चुनना।
  - हिंदी (देवनागरी) फोंट्स का ऑटोमैटिक रूटिंग (ज़ीरो टोफू बॉक्सेज़ `▯`)।
  - वीडियो टाइटल के खिलाफ टेक्स्ट का स्कोर (0-10) चेक करना।

### 4. 📁 `04_Audit_Quality_and_Viral_Scoring/`
- **मुख्य स्क्रिप्ट**: `audit.py`, `feed.py`, `promptcheck.py`
- **काम (Use)**: 
  - थंबनेल एक्सपोर्ट करने से पहले 5-पॉइंट हेयुरिस्टिक क्वालिटी ऑडिट पास करना (Phone Contrast, Color Punch, Bottom-Right Quiet, Focal Point, Off-Center)।
  - 0.3s मोबाइल फीड ग्लांस टेस्ट और वायरल चांस स्कोर (0-10) निकालना।

### 5. 📁 `05_Titles_and_Hooks_Factory/`
- **मुख्य स्क्रिप्ट**: `title.py`, `hookscore.py`, `hooks.json`
- **काम (Use)**: 
  - 100 साइकोलॉजिकल ट्रिगर्स में हाई-CTR टाइटल्स और हुक्स जनरेट करना।
  - टाइटल-थंबनेल सिनर्जी कानून: टाइटल और थंबनेल टेक्स्ट में शब्दों का ज़ीरो रिपीटेशन (No repetition)。

### 6. 📁 `06_Thumbnail_Knowledge_and_Playbooks/`
- **शामिल गाइड्स**: 55 मास्टर रेफरेंस गाइड्स 6 सब-कैटेगरीज़ में विभाजित:
  - `01_Anti_AI_and_Realism/`: एंटी-एआई पॉलिश, रियल फोटोग्राफी टेक्सचर्स, ज़ीरो प्लास्टिक एआई लुक।
  - `02_MrBeast_and_Top_Creators/`: मिस्टर बीस्ट टीयरडाउन, 6-स्टेप वर्कफ़्लो, 4Cs स्कोरिंग।
  - `03_Google_Flow_and_Prompts/`: 40-60 वर्ड नैनो बनाना प्रॉम्ट्स, फेस-लॉकिंग रोल असाइनमेंट।
  - `04_Click_Psychology_and_CTR/`: क्लिक साइकोलॉजी, क्युरियोसिटी गैप, CTR बेंचमार्क गाइड्स।
  - `05_Niche_Playbooks_23_Types/`: 23 वीडियो नीचेस के प्लेबुक्स (फाइनेंस, क्राइम, टेक आदि)।
  - `06_Style_Examples_and_Art/`: ओरिजिनल हाईलाइट बॉक्स और आर्ट कार्ड्स।

### 7. 📁 `07_AB_Split_Test_Factory/`
- **मुख्य स्क्रिप्ट**: `generate_split_tests.py`
- **काम (Use)**: YouTube Studio के "Test & Compare" फीचर के लिए 3 अलग मनोवैज्ञानिक वैरिएंट्स बनाना (Variant A: Emotion Focus, Variant B: Prop Focus, Variant C: Bold Highlight Box)।

### 8. 📁 `08_Eye_Tracking_CTR_Simulator/`
- **मुख्य स्क्रिप्ट**: `simulate_feed.py`
- **काम (Use)**: कंप्यूटर विज़न आई-ट्रैकिंग और अटेंशन हीटमैप सिमुलेट करना, और कॉम्पिटिटर्स के बीच YouTube मोबाइल डार्क-मोड फीड मॉकअप जनरेट करना (Feed Dominance स्कोरिंग)।

### 9. 📁 `09_Thumbnail_First_Frame_Synergy/`
- **काम (Use)**: थंबनेल और वीडियो के फ्रेम 0 (Frame 0) के बीच विज़ुअल निरंतरता की जांच करना ताकि ऑडियंस को क्लिकबेट का धोखा न लगे।

### 10. 📁 `10_Thumbnail_AB_Variant_Cloner/`
- **काम (Use)**: 3 अलग कलर-साइकोलॉजी वैरिएंट्स (Electric Amber, Neon Cyan, Blood Crimson) तैयार करना।

### 11. 📁 `11_Mobile_Title_Truncation_Shield/`
- **काम (Use)**: यह सुनिश्चित करना कि टाइटल 48 करैक्टर से छोटा रहे ताकि मोबाइल स्क्रीन पर '...' कटकर छुप न जाए।

### 12. 📁 `12_Title_SEO_Strategist/`
- **काम (Use)**: YouTube सर्च और ब्राउज फीचर्स के लिए हाई-कन्वर्टिंग SEO टैग्स और टाइटल्स तैयार करना।

### 13. 📁 `13_Flow_Thumbnail_Prompt_Engine/`
- **मुख्य स्क्रिप्ट**: `scripts/generate_flow_thumbnail_prompt.py`
- **काम (Use)**: 
  - सभी 13 थंबनेल स्किल्स को मिलाकर Google Flow (`Banana Nano 2.1` / `Imagen 3`) के लिए ब्रॉडकास्ट-ग्रेड सिनेमैटिक प्रॉम्प्ट्स तैयार करना।
  - **7 सिग्नेचर पोसेस**: Investigator, Pointing, Shocked, Financial Analyst, Thinking, Warning, Tech Explainer।
  - **85mm f/1.4 प्राइम लेंस & शियारोस्कूरो लाइटिंग**: वोल्यूमेट्रिक रिम लाइट, वार्म विगनेट और डार्क चारकोल टेक्सचर्ड वॉल।
  - **45% नेगेटिव स्पेस कानून**: थंबनेल के 45% हिस्से को टेक्स्ट बॉक्स और बैज के लिए पूरी तरह साफ और अनक्लटर रखना।
  - **3 मनोवैज्ञानिक कलर पैलेट्स**: Electric Amber (गोल्डन ट्रुथ), Neon Cyan (हाई-टेक), Blood Crimson (स्कैम नॉयर)।
  - **सिंगल हीरो प्रॉप**: हाथ में या टेबल पर एक टैकटाइल फिजिकल प्रॉप (गोल्डन क्लॉक, बर्निंग नोट, रेड वैक्स सील डॉसियर)।

### 14. 📁 `14_One_Click_Zero_Collision_Thumbnail_Engine/`
- **मुख्य स्क्रिप्ट**: `one_click_thumbnail_master.py`
- **काम (Use)**: 
  - **1-क्लिक ऑटोपायलट (< 5 सेकंड्स)**: 1 ही कमांड में 16:9 YouTube 4K मास्टर व 9:16 रील्स/शॉर्ट्स कवर एक साथ एक्सपोर्ट करना।
  - **ज़ीरो कोलिशन गार्ड**: इमेज के हाथ व प्रॉप्स (घड़ी, नोट्स आदि) को ऑटो-डिटेक्ट करके टेक्स्ट को सुरक्षित `top-left` स्पेस में प्लेस करना ताकि हीरो प्रॉप कभी न छुपे।
  - 1 मिनट से कम समय में परफेक्ट अनक्लटरड थंबनेल डिलीवरी।

---

### 📦 कम्पलीट पैकेज और बैकअप:
- **`01_Thumbnail_Skills_Master.zip`**: इस फोल्डर का 1-क्लिक कम्प्लीट ज़िप बैकअप जिसे आप सीधे शेयर या डाउनलोड कर सकते हैं।
- **`viral-thumbnail-master/`**: पूरा यूनिफाइड 4K टाइपोग्राफी व थंबनेल कोडबेस।
