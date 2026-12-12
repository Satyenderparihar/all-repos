# 📌 Topic 27.5: ATR Based Stop Loss

### 🖼️ Infographic Visual Concept

![ATR Based Stop Loss](../images/topic_27.5.png)

---

### 🎯 ️ Infographic Visual Concept

![ATR Based Stop Loss](../images/topic_27.5.png)

---

### 🎯 ATR क्या है?

ATR का पूरा नाम Average True Range है। यह एक Technical Indicator है, जो किसी चुने हुए Timeframe में Price movement की औसत range को मापने में मदद करता है। ATR direction नहीं बताता; यह volatility का अंदाज़ देता है।

ATR बढ़ने पर Price की range हाल के data के मुकाबले बड़ी हो सकती है। ATR घटने पर range छोटी हो सकती है। यह भविष्य की volatility की guarantee नहीं है।

### 🎯 ATR Based Stop Loss क्या है?

ATR Based Stop Loss में Stop Loss की दूरी तय करने के लिए ATR value को एक multiplier से गुणा किया जाता है। इसका उद्देश्य Stop Loss को instrument की हाल की volatility के संदर्भ में समझना है।

एक सामान्य framework:

- ATR Period: उदाहरण के लिए 14 candles
- ATR Multiplier: उदाहरण के लिए 1.5 या 2
- Stop Distance = ATR × Multiplier

यह केवल calculation का उदाहरण है। कोई एक multiplier हर instrument, Timeframe या market condition के लिए सही नहीं होता।

### 💡 काल्पनिक Calculation Example

मान लें कि किसी chart पर ATR(14) की value 10.0 price units है और उदाहरण के लिए multiplier 1.5 चुना गया है।

Stop Distance = 10.0 × 1.5 = 15.0 price units

इसका अर्थ है कि चुने गए नियम के अनुसार Stop Loss की दूरी 15.0 price units होगी। वास्तविक chart पर ATR की unit instrument और platform के price scale पर निर्भर करती है।

यदि किसी काल्पनिक Buy setup का Entry Price 2000 है, तो केवल calculation समझने के लिए Entry से 15 units नीचे Stop Loss level 1985 होगा। यह market recommendation नहीं है और न ही बताता है कि वह Stop Loss उचित है।

### 📌 ATR Period और Multiplier का प्रभाव

### 📌 ATR Period
- छोटा Period recent Price changes पर जल्दी प्रतिक्रिया दे सकता है।
- बड़ा Period अधिक candles का data शामिल करता है और बदलाव पर धीरे प्रतिक्रिया दे सकता है।

### 📌 ATR Multiplier
- छोटा Multiplier Stop Loss को करीब रखता है; सामान्य Price fluctuation से Stop Loss hit होने की संभावना बढ़ सकती है।
- बड़ा Multiplier Stop Loss को दूर रखता है; प्रति unit risk बढ़ सकता है यदि position size समान रहे।

Multiplier चुनते समय केवल कम Stop Loss या ज्यादा दूर Stop Loss का लक्ष्य न रखें। Setup, instrument, Timeframe और जोखिम की सीमा को समझना जरूरी है।

### 📌 Buy और Sell में ATR Stop Loss

ATR-based distance को entry के आसपास लागू करने के तरीके अलग-अलग strategies में बदल सकते हैं।

- **Buy setup:** कुछ methods में Stop Loss को Entry Price से ATR-based distance नीचे रखा जाता है।
- **Sell setup:** कुछ methods में Stop Loss को Entry Price से ATR-based distance ऊपर रखा जाता है।

यह एक simplified illustration है। कई traders Stop Loss को market structure, Support and Resistance या setup invalidation level के साथ जोड़ते हैं। ATR formula अकेले सही placement तय नहीं करता।

### 📌 ATR Stop Loss और Lot Size का संबंध

Stop Loss की दूरी बढ़ने पर, समान position size के साथ संभावित loss भी बढ़ सकता है। किसी तय risk limit के भीतर रहने के लिए position size की गणना अलग से करनी पड़ती है।

> [!NOTE]
> **ध्यान दें:
- ATR value को instrument के tick size, tick value और contract specifications के संदर्भ में समझें।**

- Forex pairs, Gold, Indices और CFDs में point/pip value अलग हो सकती है।
- Spread, commission, swaps और Slippage actual result बदल सकते हैं।
- Stop Loss price पर execution की guarantee नहीं देता, खासकर तेज़ market में।

Beginners के लिए पहले Demo/Simulation में calculations verify करना बेहतर है।

### 🌟 ATR Based Stop Loss के फायदे

- हाल की volatility के अनुसार Stop Distance को adjust करने का framework देता है।
- अलग volatility वाले periods को compare करने में मदद कर सकता है।
- Fixed number of points/pips की तुलना में volatility-aware approach देता है।
- Rules को स्पष्ट करके backtesting और Trading Journal में review करना आसान बना सकता है।

### 📌 सीमाएँ और आम गलतियाँ

- ATR Price direction नहीं बताता।
- ATR past data पर आधारित है; अचानक news में volatility बदल सकती है।
- हर instrument के लिए एक ही Period या Multiplier लागू करना सही नहीं माना जा सकता।
- ATR को instrument की unit समझे बिना इस्तेमाल करना गलत calculation दे सकता है।
- केवल ATR formula के कारण market structure को ignore न करें।
- Stop Loss होने से loss की अधिकतम सीमा हमेशा निश्चित नहीं रहती; gap या Slippage से execution अलग हो सकता है।
- किसी एक example को guaranteed strategy न मानें।

### 📌 Practice Checklist

- [ ] सही instrument और Timeframe चुना।
- [ ] ATR Indicator और उसका Period verify किया।
- [ ] ATR value की unit समझी।
- [ ] Multiplier को स्पष्ट rule के रूप में लिखा।
- [ ] Stop Distance calculate करके arithmetic दोबारा जाँची।
- [ ] Buy/Sell setup के अनुसार Stop Loss placement को केवल example के रूप में test किया।
- [ ] Tick value, contract size और transaction costs को समझा।
- [ ] Historical chart या Demo/Simulation में परिणाम दर्ज किए।
- [ ] अलग volatility वाले periods पर method को compare किया।

### 🧠 निष्कर्ष

ATR Based Stop Loss, Average True Range को multiplier से गुणा करके volatility के संदर्भ में Stop Distance तय करने का एक तरीका है। यह Price direction नहीं बताता और न ही किसी trade के सफल होने की guarantee देता है। इसे strategy, market structure और risk limits के साथ समझना चाहिए।

> शैक्षिक नोट: यह सामग्री learning के लिए है, financial advice या Buy/Sell recommendation नहीं। Trading में नुकसान का जोखिम होता है। पहले historical charts और Demo/Simulation पर अभ्यास करें; Profit की कोई guarantee नहीं है।

---

[📖 Read in Full Chapter](../chapters/Chapter_27_Chapter_27_Advanced_Concepts_(उन्नत_अवधारणाएँ).md) | [🏠 Master Book Index](../../README.md)

---

[📖 Read in Full Chapter](../chapters/Chapter_27_Chapter_27_Advanced_Concepts_(उन्नत_अवधारणाएँ).md) | [🏠 Master Book Index](../../README.md)
