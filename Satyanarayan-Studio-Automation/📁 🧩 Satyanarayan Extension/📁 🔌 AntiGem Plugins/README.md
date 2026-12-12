# AntiGem Custom Plugins Repository

यह repository **AntiGem** app के लिए custom `MCP` plugins और `skills` को host और manage करने के लिए बनाई गई है।

## AntiGem में इसे कैसे जोड़ें?

1. **Settings → Custom AntiGem Plugins → Repositories** खोलें।
2. `Satyenderparihar/antigem-plugins` add करें।
3. लिस्ट में दिखने वाले किसी भी plugin को 1 tap में install या update करें।
4. अगर plugin में `MCP` tools हैं, तो **Settings → Antigravity → MCP Servers → Custom AntiGem Plugin MCP** से उसे attach करें।
5. अगर plugin में `skills` हैं, तो chat में `/plu:` लिखकर उन्हें directly use करें।

## नया Plugin / Feature जोड़ने के नियम

1. हर नए plugin के लिए एक अलग folder बनाएं (जैसे `my-new-feature/`), जिसमें `manifest.json` और `worker.js` या `skills/*.md` हो।
2. `manifest.json` में हमेशा एक **unique `id`** रखें (कभी भी `google-flow` जैसे built-in `id` न रखें)।
3. Root की `antigem-plugins.json` में नए plugin की entry जोड़ें और `version` दोनों जगह (`manifest.json` और `antigem-plugins.json`) एक जैसा रखें।
4. किसी भी update पर दोनों जगह `version` बढ़ाएं (जैसे `1.0.0` → `1.0.1`) और `git push` करें।
