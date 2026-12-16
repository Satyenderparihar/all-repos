  // ---------- 9:16 reel (S3 landscape-in-reel layout) ----------
  // Top bar: hook line. Middle: the 16:9 stage at full width (1080x608), not cropped. Bottom bar: Hinglish captions.
  const VW = 1080, VH = 1920, STAGE_Y = (VH - 608) / 2;
  // caption chunks from the voiceover word times; *word* = emphasis
  const CAPS = [
    [0.01, 'चाणक्य की *3 ऐसी गुप्त नीतियाँ*'], [2.40, 'जो आपकी पूरी *ज़िंदगी* बदल सकती हैं!'],
    [4.80, '*पहली नीति—* अपनी कमज़ोरी'], [7.10, 'और अगला कदम *किसी को मत बताओ।*'],
    [9.60, 'आपकी योजना एक *राज़* रहनी चाहिए!'], [12.10, '*दूसरी नीति—* सांप ज़हरीला न भी हो,'],
    [14.80, 'तो उसे *ज़हरीला दिखना* चाहिए।'], [17.20, 'कभी भी खुद को *कमज़ोर* मत दिखाओ!'],
    [19.80, '*तीसरी नीति—* हर दोस्ती के पीछे'], [22.40, 'कोई न कोई *स्वार्थ* होता है,'],
    [24.80, 'इसलिए आंख बंद करके *भरोसा मत करो!*'], [27.30, 'कौन सी नीति सही लगी? *कमेंट* करें!'],
  ];
  const CAP_END = 29.8;
  const CAP_FONT = 'bold 66px "Noto Sans Devanagari", "Noto Sans", "Helvetica Neue", Helvetica, Arial, sans-serif';
  const AMBER = '#ffb347', CREAM = '#fff4e2';

  // the theatre surround: dark hide with the lace valance edge facing the stage
  function surround(ctx, t) {
    const g = ctx.createLinearGradient(0, 0, 0, VH);
    g.addColorStop(0, '#120703'); g.addColorStop(0.34, '#1e0d05'); g.addColorStop(0.66, '#1e0d05'); g.addColorStop(1, '#0d0502');
    ctx.fillStyle = g; ctx.fillRect(0, 0, VW, VH);
    // a faint lamp spill on the hide just above and below the screen
    const f = 1 + 0.04 * NZ.n2(t * 6.1, 0.3);
    for (const [y, dir] of [[STAGE_Y, -1], [STAGE_Y + 608, 1]]) {
      const sg = ctx.createLinearGradient(0, y, 0, y + dir * 260);
      sg.addColorStop(0, `rgba(240,140,50,${0.16 * f})`); sg.addColorStop(1, 'rgba(240,140,50,0)');
      ctx.fillStyle = sg; ctx.fillRect(0, Math.min(y, y + dir * 260), VW, 260);
    }
  }
  function captionAt(t) {
    for (let i = CAPS.length - 1; i >= 0; i--) if (t >= CAPS[i][0]) return t < (CAPS[i + 1] ? CAPS[i + 1][0] : CAP_END) ? [i, t - CAPS[i][0]] : null;
    return null;
  }
  function drawCaption(ctx, t) {
    const c = captionAt(t);
    if (!c) return;
    const [i, dt] = c, words = CAPS[i][1].split(' ').map((w) => ({ w: w.replace(/\*/g, ''), hot: w.includes('*') }));
    // join words that sit inside one *...* span
    let on = false; words.forEach((x, k) => { const raw = CAPS[i][1].split(' ')[k]; if (raw.startsWith('*')) on = true; x.hot = on; if (raw.endsWith('*') || raw.endsWith('*.') || raw.endsWith('*,')) on = false; });
    ctx.save(); ctx.font = CAP_FONT; ctx.textBaseline = 'alphabetic'; ctx.lineJoin = 'round';
    const space = ctx.measureText(' ').width, lines = [[]]; let lw = 0;
    words.forEach((x) => { x.width = ctx.measureText(x.w).width; if (lw + x.width > 940 && lines[lines.length - 1].length) { lines.push([]); lw = 0; } lines[lines.length - 1].push(x); lw += x.width + space; });
    const s = 0.86 + 0.14 * H.ease.back(cl(dt / 0.16)), cy = STAGE_Y + 608 + 230;
    ctx.translate(VW / 2, cy); ctx.scale(s, s); ctx.globalAlpha = cl(dt / 0.06);
    lines.forEach((L, li) => {
      const total = L.reduce((a, x) => a + x.width, 0) + space * (L.length - 1);
      let x = -total / 2; const y = (li - (lines.length - 1) / 2) * 84 + 24;
      L.forEach((w) => {
        ctx.lineWidth = 12; ctx.strokeStyle = '#140803'; ctx.strokeText(w.w, x, y);
        ctx.fillStyle = w.hot ? AMBER : CREAM; ctx.fillText(w.w, x, y);
        x += w.width + space;
      });
    });
    ctx.restore();
  }
  function hookBar(ctx, t) {
    const a = cl(t / 0.5);
    ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
    ctx.shadowColor = 'rgba(255,150,60,0.55)'; ctx.shadowBlur = 24;
    ctx.fillStyle = '#ffcf7a'; ctx.font = `400 104px ${FF}`; ctx.fillText('Kauwa kabhi', VW / 2, STAGE_Y - 250);
    ctx.font = `italic 400 112px ${FF}`; ctx.fillText('nahi bhoolta', VW / 2, STAGE_Y - 130);
    ctx.shadowBlur = 0; ctx.fillStyle = '#c79a66'; ctx.font = `italic 400 38px ${FF}`; ctx.fillText('University of Washington research', VW / 2, STAGE_Y - 62);
    ctx.restore();
  }
  function reelFrame(ctx, t) {
    const S = lay('stage', 1280, 720), sx = S.getContext('2d');
    explainerFrame(sx, 1280, 720, t);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
    surround(ctx, t);
    ctx.drawImage(S, 0, STAGE_Y, VW, 608);
    hookBar(ctx, t);
    drawCaption(ctx, t);
    ctx.save(); ctx.font = 'bold 30px "Helvetica Neue", Helvetica, Arial, sans-serif'; ctx.fillStyle = 'rgba(244,227,196,0.45)'; ctx.textAlign = 'right'; ctx.fillText('AST BTS', VW - 48, VH - 96); ctx.restore();
  }
