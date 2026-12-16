# 📌 Topic 14.7: Ignoring Spread Costs

### 🖼️ Infographic Visual Concept

![Ignoring Spread Costs](../images/topic_14.7.png)

---

### 🎯 ️ Infographic Visual Concept

![Ignoring Spread Costs](../images/topic_14.7.png)

---

### 📌 Spread क्या होता है?

Trading में Spread, Bid Price और Ask Price के बीच का अंतर होता है।

- **Bid Price:** वह Price जिस पर market participant खरीदने के लिए bid देता है; trading platform पर यह आम तौर पर वह Price होती है जिस पर trader Sell कर सकता है।
- **Ask Price:** वह Price जिस पर market participant बेचने के लिए offer देता है; platform पर यह आम तौर पर वह Price होती है जिस पर trader Buy कर सकता है।
- **Spread:** Ask Price और Bid Price के बीच का अंतर।

Spread instrument, broker, market conditions और liquidity के अनुसार बदल सकता है।

### 🎯 Ignoring Spread Costs क्या है?

Ignoring Spread Costs का मतलब है कि trader strategy का analysis करते समय Spread के असर को शामिल नहीं करता। वह chart पर संभावित Profit या Loss देखता है, लेकिन यह नहीं जोड़ता कि trade खोलने और बंद करने की कीमतों के बीच Spread का खर्च भी परिणाम को प्रभावित कर सकता है।

खासकर बहुत छोटे Price targets या बार-बार trades लेने वाली strategies में Spread का प्रभाव महत्वपूर्ण हो सकता है।

### 💡 एक सरल Example

मान लें किसी instrument की Bid Price 1.1000 और Ask Price 1.1002 है।

Spread = 1.1002 − 1.1000 = 0.0002

इस उदाहरण में Spread 2 pips के बराबर है, यदि उस instrument के लिए 1 pip = 0.0001 माना जाए।

Buy करते समय Entry आम तौर पर Ask Price पर होती है और Sell करते समय Bid Price पर। इसलिए position खोलते ही Price को केवल break-even तक पहुँचने के लिए Spread के प्रभाव को पार करना पड़ सकता है। वास्तविक हिसाब instrument specifications, account currency और broker execution पर निर्भर करता है।

### 📌 Spread Costs को नज़रअंदाज़ करने से क्या समस्या हो सकती है?

### 📌 Profit का अनुमान ज़्यादा हो सकता है
अगर backtest में Spread शामिल नहीं है, तो strategy का result वास्तविक trading conditions से बेहतर दिखाई दे सकता है।

### 📌 छोटे Targets पर बड़ा असर
यदि Take Profit target Spread की तुलना में बहुत छोटा है, तो Spread संभावित net result को काफी प्रभावित कर सकता है।

### 📌 बार-बार Trading की लागत
अधिक trades लेने पर Spread का cumulative effect बढ़ सकता है। Commission और अन्य costs भी अलग से लागू हो सकते हैं।

### 📌 अलग-अलग Broker के Results अलग हो सकते हैं
Spread हर broker और market condition में समान नहीं रहता। इसलिए एक platform पर मिला result दूसरे पर वैसा ही हो, यह ज़रूरी नहीं।

### 📌 Strategy का गलत मूल्यांकन
Spread और अन्य trading costs को शामिल न करने से Win Rate, average Profit/Loss और overall expectancy का आकलन भ्रामक हो सकता है।

### 📊 Spread, Commission और Slippage में अंतर

| **Term** | **अर्थ** |
| :--- | :--- |
| Spread | Bid और Ask Price का अंतर |
| Commission | Broker द्वारा कुछ products या accounts पर लिया जाने वाला शुल्क |
| Slippage | Order की requested Price और actual execution Price में अंतर |
| Swap/Financing | कुछ positions को रात भर रखने पर लगने वाला financing cost या credit; नियम product और broker पर निर्भर करते हैं |

ये अलग-अलग चीज़ें हैं। किसी strategy की लागत समझने के लिए लागू होने वाली सभी costs देखना ज़रूरी है।

### 📌 Spread Costs को सही तरीके से कैसे शामिल करें?

1. **Instrument specifications देखें:** Pip size, contract size और tick value को समझें।
2. **Broker की pricing जाँचें:** सामान्य और volatile market conditions में Spread कैसा बदलता है, यह देखें।
3. **Backtesting में costs शामिल करें:** उपलब्ध हो तो realistic Spread, Commission और Slippage assumptions का इस्तेमाल करें।
4. **Net results देखें:** केवल gross Profit नहीं, costs के बाद का परिणाम evaluate करें।
5. **अलग market conditions test करें:** सामान्य समय और अधिक volatility वाले समय में costs बदल सकती हैं।
6. **Trade frequency देखें:** अधिक trades वाली strategy में costs का कुल असर विशेष रूप से जाँचें।
7. **Demo/Simulation में अभ्यास करें:** Execution conditions को समझें, लेकिन ध्यान रखें कि demo results live execution की पूरी नकल नहीं करते।

### 🚀 Beginners की आम गलतियाँ

- Chart पर दिखे Price movement को पूरा Profit मान लेना।
- Spread को fixed समझना।
- Backtest में Spread और Commission को छोड़ देना।
- केवल Win Rate देखना, net result नहीं।
- यह मानना कि हर broker का Spread समान होगा।
- News या कम liquidity के समय Spread बढ़ने की संभावना को न देखना।

### 📌 Practice Checklist

- [ ] मुझे Bid और Ask Price का अंतर समझ में आता है।
- [ ] Instrument का pip/tick size पता है।
- [ ] Broker के Spread और Commission rules देखे हैं।
- [ ] Backtest में realistic transaction costs शामिल हैं।
- [ ] Gross और net results अलग-अलग देखे हैं।
- [ ] Slippage और अन्य लागू costs पर विचार किया है।
- [ ] Demo/simulation में execution conditions को review किया है।

### 🧠 निष्कर्ष

Spread Costs को नज़रअंदाज़ करने से strategy के Profit या Loss का अनुमान वास्तविकता से अलग हो सकता है। Strategy को evaluate करते समय Spread के साथ Commission, Slippage और जहाँ लागू हो financing costs को भी शामिल करना चाहिए।

**एक लाइन में:** Ignoring Spread Costs = Trading strategy के results निकालते समय Bid और Ask के अंतर से होने वाले खर्च को शामिल न करना।

> शैक्षिक नोट: यह सामग्री learning के लिए है, financial advice या Buy/Sell recommendation नहीं। Forex और leveraged trading में नुकसान हो सकता है; किसी strategy से Profit की guarantee नहीं मिलती।

---

[📖 Read in Full Chapter](../chapters/Chapter_14_Chapter_14_Common_Mistakes_(सामान्य_गलतियाँ).md) | [🏠 Master Book Index](../../README.md)

---

[📖 Read in Full Chapter](../chapters/Chapter_14_Chapter_14_Common_Mistakes_(सामान्य_गलतियाँ).md) | [🏠 Master Book Index](../../README.md)
