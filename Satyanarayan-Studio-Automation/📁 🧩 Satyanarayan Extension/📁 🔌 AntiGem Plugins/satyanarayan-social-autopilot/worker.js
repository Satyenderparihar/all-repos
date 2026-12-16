const PLATFORMS = {
  instagram: {
    url: 'https://www.instagram.com/',
    hosts: ['instagram.com'],
    createBtns: ['svg[aria-label*="New post" i]', 'a[href*="/create"]', '[aria-label*="New post" i]', '[aria-label*="Create" i]'],
    composers: ['div[aria-label*="Write a caption" i][contenteditable="true"]', 'textarea[aria-label*="caption" i]', 'div[role="textbox"][contenteditable="true"]'],
    publishBtns: ['div[role="button"]:has-text("Share")', 'button:not([disabled])', '[aria-label*="Share" i]'],
    fileSel: 'input[type="file"]'
  },
  facebook: {
    url: 'https://www.facebook.com/',
    hosts: ['facebook.com', 'm.facebook.com'],
    createBtns: ['[aria-label*="Create a post" i]', '[role="button"][aria-label*="What\'s on your mind" i]'],
    composers: ['div[role="dialog"] div[role="textbox"][contenteditable="true"]', 'div[role="textbox"][contenteditable="true"]', 'textarea'],
    publishBtns: ['div[aria-label="Post"][role="button"]', 'button[type="submit"]'],
    fileSel: 'input[type="file"]'
  },
  x: {
    url: 'https://x.com/compose/post',
    hosts: ['x.com'],
    createBtns: ['a[data-testid="SideNav_NewTweet_Button"]', 'a[href="/compose/post"]'],
    composers: ['div[data-testid="tweetTextarea_0"][contenteditable="true"]', 'div[role="textbox"][contenteditable="true"]'],
    publishBtns: ['button[data-testid="tweetButton"]', 'button[data-testid="tweetButtonInline"]'],
    fileSel: 'input[data-testid="fileInput"], input[type="file"]'
  }
};

function matchesPlatform(url, cfg) {
  if (!url) return false;
  try {
    const h = new URL(url).hostname.toLowerCase();
    return cfg.hosts.some((x) => h === x || h.endsWith(`.${x}`));
  } catch {
    return false;
  }
}

async function waitForTab(tabId, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    const t = await chrome.tabs.get(tabId);
    if (t.status === 'complete' && t.url && !t.url.startsWith('about:')) return t;
    await new Promise((r) => setTimeout(r, 400));
  }
  return await chrome.tabs.get(tabId);
}

async function findOrOpenTab(platform, openIfMissing = false, explicitTabId = null) {
  const cfg = PLATFORMS[platform];
  if (!cfg) throw new Error(`Unknown platform: ${platform}`);
  if (Number.isInteger(explicitTabId)) return await chrome.tabs.get(explicitTabId);
  const tabs = await chrome.tabs.query({});
  const match = tabs.find((t) => matchesPlatform(t.url, cfg));
  if (match) return match;
  if (!openIfMissing) {
    throw new Error(`No open ${platform} tab found. Open ${cfg.url} or pass open_if_missing=true.`);
  }
  const created = await chrome.tabs.create({ url: cfg.url, active: true });
  return await waitForTab(created.id);
}

async function inspectTab(tab, cfg, name) {
  const [res] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    world: 'MAIN',
    args: [cfg.composers, name],
    func: (compSels, plat) => {
      const url = location.href;
      const lower = (document.body?.innerText || '').slice(0, 1500).toLowerCase();
      const loginNeeded = /\/accounts\/login|\/login|checkpoint/i.test(url) ||
        /(log in|sign up for instagram|create new account)/.test(lower) && !document.querySelector('nav, [role="navigation"]');
      let composerFound = null;
      for (const s of compSels) {
        if (document.querySelector(s)) { composerFound = s; break; }
      }
      return {
        platform: plat,
        url,
        title: document.title,
        logged_in_likely: !loginNeeded,
        composer_selector: composerFound,
        file_inputs: document.querySelectorAll('input[type="file"]').length
      };
    }
  });
  return { tab_id: tab.id, ...res.result };
}

async function handleSessionCheck(args) {
  const plat = args?.platform || 'all';
  if (plat !== 'all') {
    const cfg = PLATFORMS[plat];
    if (!cfg) throw new Error(`Unknown platform: ${plat}`);
    const tab = await findOrOpenTab(plat, args?.open_if_missing === true);
    return await inspectTab(tab, cfg, plat);
  }
  const tabs = await chrome.tabs.query({});
  const out = [];
  for (const t of tabs) {
    for (const [name, cfg] of Object.entries(PLATFORMS)) {
      if (matchesPlatform(t.url, cfg)) {
        try {
          out.push(await inspectTab(t, cfg, name));
        } catch (err) {
          out.push({ tab_id: t.id, platform: name, url: t.url, error: err?.message || String(err) });
        }
      }
    }
  }
  return { open_social_tabs: out.length, tabs: out };
}

async function handleExtractFeedIntel(args) {
  const plat = args?.platform;
  const cfg = PLATFORMS[plat];
  if (!cfg) throw new Error(`Unknown platform: ${plat}`);

  let tab = null;
  if (typeof args?.url === 'string' && args.url.trim()) {
    const targetUrl = args.url.trim();
    if (!matchesPlatform(targetUrl, cfg)) {
      throw new Error(`url does not match platform ${plat}`);
    }
    const existing = await findOrOpenTab(plat, true, args?.tab_id);
    await chrome.tabs.update(existing.id, { url: targetUrl, active: true });
    tab = await waitForTab(existing.id);
  } else {
    tab = await findOrOpenTab(plat, false, args?.tab_id);
  }

  const [res] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    world: 'MAIN',
    func: () => {
      const text = (document.body?.innerText || '').replace(/\n{3,}/g, '\n\n').trim();
      const hashtags = Array.from(new Set((text.match(/#[A-Za-z0-9_\u0900-\u097F]+/g) || []))).slice(0, 30);
      const links = Array.from(document.querySelectorAll('a[href*="/reel/"], a[href*="/p/"], a[href*="/status/"], a[href*="/videos/"]'))
        .slice(0, 25)
        .map((a) => ({ text: (a.innerText || '').trim().slice(0, 80), href: a.href }));
      const media = Array.from(document.querySelectorAll('video[src], img[src]'))
        .map((m) => ({ tag: m.tagName.toLowerCase(), src: m.currentSrc || m.src }))
        .filter((x) => x.src && x.src.startsWith('http'))
        .slice(0, 15);
      return {
        url: location.href,
        title: document.title,
        hashtags,
        post_links: links,
        media,
        text_preview: text.slice(0, 5000)
      };
    }
  });
  return { platform: plat, tab_id: tab.id, ...res.result };
}

async function tapBest(tabId, selectors) {
  const [pos] = await chrome.scripting.executeScript({
    target: { tabId },
    world: 'MAIN',
    args: [selectors],
    func: (sels) => {
      for (const s of sels) {
        if (s.includes(':has-text(')) continue;
        const el = document.querySelector(s);
        if (!el) continue;
        const r = el.getBoundingClientRect();
        if (r.width <= 0 || r.height <= 0) continue;
        const v = window.visualViewport;
        return {
          found: true,
          selector: s,
          fx: Math.min(0.99, Math.max(0.01, (r.left + r.width / 2 - (v?.offsetLeft || 0)) / (v?.width || window.innerWidth))),
          fy: Math.min(0.99, Math.max(0.01, (r.top + r.height / 2 - (v?.offsetTop || 0)) / (v?.height || window.innerHeight)))
        };
      }
      return { found: false };
    }
  });
  if (!pos.result.found) return false;
  await chrome.antigem.automation({ tabId, tap: { fx: pos.result.fx, fy: pos.result.fy } });
  return pos.result.selector;
}

async function handlePrepareUpload(args) {
  const plat = args?.platform;
  const cfg = PLATFORMS[plat];
  if (!cfg) throw new Error(`Unknown platform: ${plat}`);
  if (typeof args?.caption !== 'string') {
    throw new Error('caption must be a string');
  }

  const tab = await findOrOpenTab(plat, true, args?.tab_id);
  await chrome.tabs.update(tab.id, { active: true });
  await chrome.antigem.automation({ tabId: tab.id, busy: true });

  try {
    let uploadResult = null;
    if (Array.isArray(args?.files) && args.files.length) {
      await tapBest(tab.id, cfg.createBtns);
      await new Promise((r) => setTimeout(r, 700));
      uploadResult = await chrome.antigem.uploadFiles({
        tabId: tab.id,
        files: args.files,
        selector: cfg.fileSel
      }).catch((e) => ({ error: e?.message || String(e) }));
      await new Promise((r) => setTimeout(r, 1200));
    }

    const [typeRes] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      world: 'MAIN',
      args: [cfg.composers, args.caption],
      func: (sels, text) => {
        let box = null;
        for (const s of sels) {
          const el = document.querySelector(s);
          if (el && el.getBoundingClientRect().width > 0) { box = el; break; }
        }
        if (!box) return { filled: false, reason: 'Caption/composer box not open yet' };
        box.scrollIntoView({ block: 'center' });
        box.focus();
        if (box.isContentEditable) {
          document.execCommand('insertText', false, text);
        } else {
          box.value = text;
          box.dispatchEvent(new Event('input', { bubbles: true }));
        }
        return { filled: true, length: text.length };
      }
    });

    let published = false;
    if (args?.confirm_publish === true && typeRes.result?.filled) {
      await new Promise((r) => setTimeout(r, 500));
      published = Boolean(await tapBest(tab.id, cfg.publishBtns));
    }

    return {
      ok: true,
      platform: plat,
      tab_id: tab.id,
      upload: uploadResult,
      caption_status: typeRes.result,
      published,
      note: args?.confirm_publish === true
        ? 'Publish attempted; verify final post status on tab.'
        : 'Prepared draft safely (confirm_publish=false). Review tab before posting.'
    };
  } finally {
    await chrome.antigem.automation({ tabId: tab.id, busy: false }).catch(() => {});
  }
}

async function handleQueue(args) {
  const action = args?.action;
  const key = 'social_crosspost_queue';
  const stored = await chrome.storage.local.get(key);
  const list = Array.isArray(stored[key]) ? stored[key] : [];

  if (action === 'list') {
    return { count: list.length, items: list };
  }
  if (action === 'add') {
    if (!args?.item || typeof args.item !== 'object') {
      throw new Error('item object is required for add');
    }
    const entry = {
      id: `q_${Date.now()}`,
      status: 'pending',
      created_at: new Date().toISOString(),
      ...args.item
    };
    list.push(entry);
    await chrome.storage.local.set({ [key]: list });
    return { ok: true, added: entry, count: list.length };
  }
  if (typeof args?.id !== 'string' || !args.id.trim()) {
    throw new Error('id is required for mark_done and delete');
  }
  const targetId = args.id.trim();
  if (action === 'mark_done') {
    const found = list.find((x) => x.id === targetId);
    if (!found) throw new Error(`Queue item not found: ${targetId}`);
    found.status = 'done';
    found.done_at = new Date().toISOString();
    await chrome.storage.local.set({ [key]: list });
    return { ok: true, updated: found };
  }
  if (action === 'delete') {
    const next = list.filter((x) => x.id !== targetId);
    await chrome.storage.local.set({ [key]: next });
    return { ok: true, deleted: targetId, count: next.length };
  }
  throw new Error(`Unknown action: ${action}`);
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    const args = message.args || {};
    switch (message.tool) {
      case 'social_session_check':
        return await handleSessionCheck(args);
      case 'social_extract_feed_intel':
        return await handleExtractFeedIntel(args);
      case 'social_prepare_upload':
        return await handlePrepareUpload(args);
      case 'social_queue':
        return await handleQueue(args);
      default:
        throw new Error(`Unknown tool: ${message.tool}`);
    }
  })().then(sendResponse, (error) => {
    sendResponse({
      isError: true,
      content: [{ type: 'text', text: error?.message || String(error) }]
    });
  });

  return true;
});
