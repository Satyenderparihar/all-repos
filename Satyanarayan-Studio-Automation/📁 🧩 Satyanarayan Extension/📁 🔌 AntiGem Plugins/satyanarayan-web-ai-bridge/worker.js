const PROVIDERS = {
  chatgpt: {
    url: 'https://chatgpt.com/',
    hosts: ['chatgpt.com'],
    composers: ['#prompt-textarea', 'div[contenteditable="true"]', 'textarea'],
    sends: ['button[data-testid="send-button"]', 'button[aria-label*="Send"]', 'button[type="submit"]'],
    replies: ['[data-message-author-role="assistant"]', 'article', '.markdown']
  },
  claude: {
    url: 'https://claude.ai/new',
    hosts: ['claude.ai'],
    composers: ['div.ProseMirror[contenteditable="true"]', 'div[contenteditable="true"]', 'textarea'],
    sends: ['button[aria-label*="Send"]', 'button[data-testid="send-button"]', 'button[type="submit"]'],
    replies: ['[data-testid="assistant-message"]', '.font-claude-message', '.prose']
  },
  grok: {
    url: 'https://grok.com/',
    hosts: ['grok.com', 'x.com'],
    composers: ['textarea', 'div[contenteditable="true"]'],
    sends: ['button[aria-label*="Send"]', 'button[aria-label*="Submit"]', 'button[type="submit"]'],
    replies: ['.message-bubble', '[class*="response"]', 'article', '.prose']
  },
  gemini: {
    url: 'https://gemini.google.com/app',
    hosts: ['gemini.google.com'],
    composers: ['rich-textarea div[contenteditable="true"]', 'div[contenteditable="true"][role="textbox"]', 'textarea'],
    sends: ['button.send-button', 'button[aria-label*="Send"]', 'button[mattooltip*="Send"]'],
    replies: ['model-response', 'message-content', '.model-response-text']
  },
  aistudio: {
    url: 'https://aistudio.google.com/prompts/new_chat',
    hosts: ['aistudio.google.com'],
    composers: ['textarea', 'div[contenteditable="true"]'],
    sends: ['button[aria-label*="Run"]', 'button.run-button', 'button[type="submit"]'],
    replies: ['ms-chat-turn[data-turn-role="Model"]', '.model-prompt-container', '.markdown']
  },
  suno: {
    url: 'https://suno.com/create',
    hosts: ['suno.com'],
    composers: ['textarea[placeholder*="song" i]', 'textarea', 'div[contenteditable="true"]'],
    sends: ['button[aria-label*="Create"]', 'button:not([disabled])'],
    replies: ['[data-testid="song-row"]', 'audio[src]', '[class*="clip"]']
  }
};

function matchesProvider(tabUrl, cfg) {
  if (!tabUrl) return false;
  try {
    const host = new URL(tabUrl).hostname.toLowerCase();
    return cfg.hosts.some((h) => host === h || host.endsWith(`.${h}`));
  } catch {
    return false;
  }
}

async function waitForTabComplete(tabId, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    const tab = await chrome.tabs.get(tabId);
    if (tab.status === 'complete' && tab.url && !tab.url.startsWith('about:')) {
      return tab;
    }
    await new Promise((r) => setTimeout(r, 400));
  }
  return await chrome.tabs.get(tabId);
}

async function findOrOpenProviderTab(provider, openIfMissing = false, explicitTabId = null) {
  const cfg = PROVIDERS[provider];
  if (!cfg) throw new Error(`Unknown provider: ${provider}`);

  if (Number.isInteger(explicitTabId)) {
    return await chrome.tabs.get(explicitTabId);
  }

  const tabs = await chrome.tabs.query({});
  const match = tabs.find((t) => matchesProvider(t.url, cfg));
  if (match) return match;

  if (!openIfMissing) {
    throw new Error(`No open tab found for ${provider}. Open ${cfg.url} in AntiGem browser or pass open_if_missing=true.`);
  }
  const created = await chrome.tabs.create({ url: cfg.url, active: true });
  return await waitForTabComplete(created.id);
}

async function inspectProviderTab(tab, cfg, providerName) {
  const [res] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    world: 'MAIN',
    args: [cfg.composers, cfg.sends, providerName],
    func: (composerSels, sendSels, name) => {
      const findFirst = (sels) => {
        for (const s of sels) {
          const el = document.querySelector(s);
          if (el) {
            const r = el.getBoundingClientRect();
            if (r.width > 0 && r.height > 0) return s;
          }
        }
        return null;
      };
      const url = location.href;
      const textLower = (document.body?.innerText || '').slice(0, 1500).toLowerCase();
      const loginWall = /accounts\.google\.com|auth0|login|sign in/i.test(url) ||
        (!findFirst(composerSels) && /(log in|sign in|create account|continue with google)/.test(textLower));
      return {
        provider: name,
        url,
        title: document.title,
        composer_selector: findFirst(composerSels),
        send_selector: findFirst(sendSels),
        file_inputs: document.querySelectorAll('input[type="file"]').length,
        logged_in_ready: Boolean(findFirst(composerSels)) && !loginWall
      };
    }
  });
  return { tab_id: tab.id, ...res.result };
}

async function handleSessionCheck(args) {
  const provider = args?.provider || 'all';
  if (provider !== 'all') {
    const cfg = PROVIDERS[provider];
    if (!cfg) throw new Error(`Unknown provider: ${provider}`);
    const tab = await findOrOpenProviderTab(provider, args?.open_if_missing === true);
    return await inspectProviderTab(tab, cfg, provider);
  }

  const tabs = await chrome.tabs.query({});
  const checked = [];
  for (const t of tabs) {
    for (const [name, cfg] of Object.entries(PROVIDERS)) {
      if (matchesProvider(t.url, cfg)) {
        try {
          checked.push(await inspectProviderTab(t, cfg, name));
        } catch (err) {
          checked.push({ tab_id: t.id, provider: name, url: t.url, error: err?.message || String(err) });
        }
      }
    }
  }
  return { open_ai_tabs: checked.length, tabs: checked };
}

async function readRepliesFromTab(tabId, cfg, maxChars = 8000) {
  const [res] = await chrome.scripting.executeScript({
    target: { tabId },
    world: 'MAIN',
    args: [cfg.replies, maxChars],
    func: (replySels, limit) => {
      let nodes = [];
      for (const s of replySels) {
        const found = Array.from(document.querySelectorAll(s));
        if (found.length) {
          nodes = found;
          break;
        }
      }
      const messages = nodes.slice(-3).map((n) => (n.innerText || '').trim()).filter(Boolean);
      const lastReply = messages.length ? messages[messages.length - 1] : '';
      const media = Array.from(document.querySelectorAll('audio[src], video[src], source[src]'))
        .map((m) => m.src || m.currentSrc)
        .filter((u) => u && u.startsWith('http'))
        .slice(-10);
      return {
        url: location.href,
        reply_count: nodes.length,
        latest_reply: lastReply.slice(0, limit),
        truncated: lastReply.length > limit,
        media_urls: media
      };
    }
  });
  return res.result;
}

async function handleAsk(args) {
  const provider = args?.provider;
  const cfg = PROVIDERS[provider];
  if (!cfg) throw new Error(`Unknown provider: ${provider}`);
  if (typeof args?.prompt !== 'string' || !args.prompt.trim()) {
    throw new Error('prompt must be a non-empty string');
  }

  const tab = await findOrOpenProviderTab(provider, true, args?.tab_id);
  await chrome.tabs.update(tab.id, { active: true });

  await chrome.antigem.automation({ tabId: tab.id, busy: true });
  try {
    const before = await readRepliesFromTab(tab.id, cfg, 2000).catch(() => ({ latest_reply: '' }));
    const [prep] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      world: 'MAIN',
      args: [cfg.composers, cfg.sends, args.prompt],
      func: (composerSels, sendSels, promptText) => {
        let box = null;
        for (const s of composerSels) {
          const el = document.querySelector(s);
          if (el && el.getBoundingClientRect().width > 0) { box = el; break; }
        }
        if (!box) throw new Error('Composer input not found (please ensure you are logged in)');
        box.scrollIntoView({ block: 'center' });
        box.focus();
        if (box.isContentEditable) {
          document.execCommand('selectAll', false, null);
          document.execCommand('insertText', false, promptText);
        } else {
          const proto = box.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
          const setter = Object.getOwnPropertyDescriptor(proto, 'value')?.set;
          if (setter) setter.call(box, promptText);
          else box.value = promptText;
          box.dispatchEvent(new Event('input', { bubbles: true }));
          box.dispatchEvent(new Event('change', { bubbles: true }));
        }

        let sendBtn = null;
        for (const s of sendSels) {
          const btn = document.querySelector(s);
          if (btn && !btn.disabled && btn.getBoundingClientRect().width > 0) {
            sendBtn = btn;
            break;
          }
        }
        if (!sendBtn) {
          box.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', keyCode: 13, bubbles: true }));
          return { submitted_via: 'enter_key', tap: null };
        }
        const r = sendBtn.getBoundingClientRect();
        const v = window.visualViewport;
        return {
          submitted_via: 'native_tap',
          tap: {
            fx: Math.min(0.99, Math.max(0.01, (r.left + r.width / 2 - (v?.offsetLeft || 0)) / (v?.width || window.innerWidth))),
            fy: Math.min(0.99, Math.max(0.01, (r.top + r.height / 2 - (v?.offsetTop || 0)) / (v?.height || window.innerHeight)))
          }
        };
      }
    });

    if (prep.result.tap) {
      await new Promise((r) => setTimeout(r, 250));
      await chrome.antigem.automation({ tabId: tab.id, tap: prep.result.tap });
    }

    const waitSec = typeof args?.wait_seconds === 'number' ? Math.min(Math.max(args.wait_seconds, 0), 60) : 15;
    if (waitSec === 0) {
      return { ok: true, provider, tab_id: tab.id, submitted_via: prep.result.submitted_via, note: 'Submitted; call web_ai_read_reply to fetch response' };
    }

    const deadline = Date.now() + waitSec * 1000;
    let lastText = '';
    let stableHits = 0;
    while (Date.now() < deadline) {
      await new Promise((r) => setTimeout(r, 1500));
      const cur = await readRepliesFromTab(tab.id, cfg, 8000);
      if (cur.latest_reply && cur.latest_reply !== before.latest_reply) {
        if (cur.latest_reply === lastText) {
          stableHits += 1;
          if (stableHits >= 2) {
            return { ok: true, provider, tab_id: tab.id, submitted_via: prep.result.submitted_via, ...cur };
          }
        } else {
          lastText = cur.latest_reply;
          stableHits = 0;
        }
      }
    }

    const finalRead = await readRepliesFromTab(tab.id, cfg, 8000);
    return { ok: true, provider, tab_id: tab.id, submitted_via: prep.result.submitted_via, partial: true, ...finalRead };
  } finally {
    await chrome.antigem.automation({ tabId: tab.id, busy: false }).catch(() => {});
  }
}

async function handleReadReply(args) {
  const provider = args?.provider;
  const cfg = PROVIDERS[provider];
  if (!cfg) throw new Error(`Unknown provider: ${provider}`);
  const tab = await findOrOpenProviderTab(provider, false, args?.tab_id);
  const maxChars = Number.isInteger(args?.max_chars) ? Math.min(Math.max(args.max_chars, 200), 20000) : 8000;
  return { provider, tab_id: tab.id, ...(await readRepliesFromTab(tab.id, cfg, maxChars)) };
}

async function handleUpload(args) {
  const provider = args?.provider;
  const cfg = PROVIDERS[provider];
  if (!cfg) throw new Error(`Unknown provider: ${provider}`);
  if (!Array.isArray(args?.files) || !args.files.length || args.files.length > 5) {
    throw new Error('files must be an array of 1 to 5 local file paths');
  }
  const tab = await findOrOpenProviderTab(provider, false, args?.tab_id);
  await chrome.antigem.automation({ tabId: tab.id, busy: true });
  try {
    const opts = { tabId: tab.id, files: args.files };
    if (typeof args?.selector === 'string' && args.selector.trim()) {
      opts.selector = args.selector.trim();
    }
    return await chrome.antigem.uploadFiles(opts);
  } finally {
    await chrome.antigem.automation({ tabId: tab.id, busy: false }).catch(() => {});
  }
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    const args = message.args || {};
    switch (message.tool) {
      case 'web_ai_session_check':
        return await handleSessionCheck(args);
      case 'web_ai_ask':
        return await handleAsk(args);
      case 'web_ai_read_reply':
        return await handleReadReply(args);
      case 'web_ai_upload':
        return await handleUpload(args);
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
