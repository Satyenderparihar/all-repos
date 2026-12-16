const STUDIO_URL = 'https://studio.youtube.com/';

function isYtHost(url, hosts) {
  if (!url) return false;
  try {
    const h = new URL(url).hostname.toLowerCase();
    return hosts.some((x) => h === x || h.endsWith(`.${x}`));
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

async function findTab(hosts, fallbackUrl, openIfMissing = false, explicitTabId = null) {
  if (Number.isInteger(explicitTabId)) return await chrome.tabs.get(explicitTabId);
  const tabs = await chrome.tabs.query({});
  const found = tabs.find((t) => isYtHost(t.url, hosts));
  if (found) return found;
  if (!openIfMissing) {
    throw new Error(`No matching YouTube tab open. Open ${fallbackUrl} first or pass open_if_missing=true.`);
  }
  const created = await chrome.tabs.create({ url: fallbackUrl, active: true });
  return await waitForTab(created.id);
}

async function tapElement(tabId, selectors) {
  const [pos] = await chrome.scripting.executeScript({
    target: { tabId },
    world: 'MAIN',
    args: [selectors],
    func: (sels) => {
      for (const s of sels) {
        const el = document.querySelector(s);
        if (!el) continue;
        el.scrollIntoView({ block: 'center', inline: 'center' });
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

async function handleStudioStatus(args) {
  const tab = await findTab(['studio.youtube.com'], STUDIO_URL, args?.open_if_missing === true, args?.tab_id);
  const [res] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    world: 'MAIN',
    func: () => {
      const url = location.href;
      const loginNeeded = /accounts\.google\.com/i.test(url);
      const createBtn = Boolean(document.querySelector('#create-icon, ytcp-button#create-icon, [aria-label*="Create" i], [aria-label*="Upload" i]'));
      const fileInput = document.querySelectorAll('input[type="file"][name="Filedata"], input[type="file"]').length;
      const titleBox = Boolean(document.querySelector('#textbox[aria-label*="title" i], ytcp-social-suggestions-textbox #textbox'));
      const channelName = (document.querySelector('#channel-title, .channel-name, ytcp-entity-page #entity-name')?.innerText || '').trim();
      return {
        url,
        title: document.title,
        logged_in: !loginNeeded && (createBtn || Boolean(channelName) || fileInput > 0),
        login_required: loginNeeded,
        channel_name: channelName || null,
        has_create_button: createBtn,
        file_inputs: fileInput,
        upload_dialog_open: titleBox || fileInput > 0
      };
    }
  });
  return { tab_id: tab.id, ...res.result };
}

async function handleExtractVideoIntel(args) {
  let tab = null;
  if (typeof args?.url === 'string' && args.url.trim()) {
    const u = args.url.trim();
    if (!/^https?:\/\/(www\.|m\.|studio\.)?youtube\.com\/|^https?:\/\/youtu\.be\//i.test(u)) {
      throw new Error('url must be a youtube.com or youtu.be URL');
    }
    const active = await chrome.tabs.query({ active: true });
    if (active.length) {
      await chrome.tabs.update(active[0].id, { url: u, active: true });
      tab = await waitForTab(active[0].id);
    } else {
      const created = await chrome.tabs.create({ url: u, active: true });
      tab = await waitForTab(created.id);
    }
  } else {
    tab = await findTab(['youtube.com', 'm.youtube.com'], 'https://www.youtube.com/', false, args?.tab_id);
  }

  const maxComments = Number.isInteger(args?.max_comments) ? Math.min(Math.max(args.max_comments, 0), 50) : 15;
  const [res] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    world: 'MAIN',
    args: [maxComments],
    func: (commentLimit) => {
      const text = (sel) => (document.querySelector(sel)?.innerText || '').trim();
      const title = text('h1.ytd-watch-metadata yt-formatted-string, h1.title, h2.slim-video-information-title, meta[name="title"]') || document.title;
      const channel = text('#channel-name a, ytd-channel-name a, .slim-owner-icon-and-title a');
      const description = text('#description-inline-expander, ytd-text-inline-expander, .slim-video-metadata-description');
      const stats = text('#info-strings, ytd-watch-info-text, .slim-video-information-subtitle');
      const tags = Array.from(document.querySelectorAll('a[href*="/hashtag/"]'))
        .map((a) => a.innerText.trim())
        .filter(Boolean)
        .slice(0, 20);
      const comments = Array.from(document.querySelectorAll('ytd-comment-thread-renderer #content-text, .comment-text'))
        .slice(0, commentLimit)
        .map((c) => c.innerText.trim())
        .filter(Boolean);
      const channelVideos = Array.from(document.querySelectorAll('a#video-title, a.media-item-title-link, h3 a[href*="/watch"], a[href*="/shorts/"]'))
        .slice(0, 20)
        .map((a) => ({ title: (a.innerText || a.getAttribute('title') || '').trim(), href: a.href }))
        .filter((v) => v.title && v.href);

      return {
        url: location.href,
        title,
        channel: channel || null,
        stats: stats || null,
        hashtags: tags,
        description: description.slice(0, 4000),
        comments_count: comments.length,
        comments,
        listed_videos: channelVideos
      };
    }
  });
  return { tab_id: tab.id, ...res.result };
}

async function handleStudioUploadVideo(args) {
  if (typeof args?.video_path !== 'string' || !args.video_path.trim()) {
    throw new Error('video_path is required');
  }
  if (typeof args?.title !== 'string' || !args.title.trim()) {
    throw new Error('title is required');
  }
  const title = args.title.trim().slice(0, 100);
  const description = typeof args?.description === 'string' ? args.description : '';

  const tab = await findTab(['studio.youtube.com'], STUDIO_URL, true, args?.tab_id);
  await chrome.tabs.update(tab.id, { active: true });
  await chrome.antigem.automation({ tabId: tab.id, busy: true });

  try {
    const status = await handleStudioStatus({ tab_id: tab.id });
    if (status.login_required) {
      throw new Error('Google login required on studio.youtube.com tab (keep mobile mode on while signing in).');
    }

    if (!status.upload_dialog_open) {
      await tapElement(tab.id, ['#create-icon', 'ytcp-button#create-icon', '[aria-label*="Create" i]']);
      await new Promise((r) => setTimeout(r, 700));
      await tapElement(tab.id, ['#text-item-0', 'tp-yt-paper-item[test-id="upload"]', '[aria-label*="Upload videos" i]']);
      await new Promise((r) => setTimeout(r, 900));
    }

    const uploadRes = await chrome.antigem.uploadFiles({
      tabId: tab.id,
      files: [args.video_path.trim()],
      selector: 'input[type="file"][name="Filedata"], input[type="file"]'
    });

    await new Promise((r) => setTimeout(r, 2000));

    const [metaRes] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      world: 'MAIN',
      args: [title, description],
      func: (vidTitle, vidDesc) => {
        const boxes = Array.from(document.querySelectorAll('ytcp-social-suggestions-textbox #textbox[contenteditable="true"], #textbox[contenteditable="true"]'));
        let titleSet = false;
        let descSet = false;
        if (boxes[0]) {
          boxes[0].focus();
          document.execCommand('selectAll', false, null);
          document.execCommand('insertText', false, vidTitle);
          titleSet = true;
        }
        if (boxes[1] && vidDesc) {
          boxes[1].focus();
          document.execCommand('selectAll', false, null);
          document.execCommand('insertText', false, vidDesc);
          descSet = true;
        }
        return { titleSet, descSet, found_textboxes: boxes.length };
      }
    });

    let thumbRes = null;
    if (typeof args?.thumbnail_path === 'string' && args.thumbnail_path.trim()) {
      thumbRes = await chrome.antigem.uploadFiles({
        tabId: tab.id,
        files: [args.thumbnail_path.trim()],
        selector: 'input#file-loader[type="file"], input[type="file"][accept*="image"]'
      }).catch((e) => ({ error: e?.message || String(e) }));
    }

    return {
      ok: true,
      tab_id: tab.id,
      video_upload: uploadRes,
      metadata: metaRes.result,
      thumbnail_upload: thumbRes,
      note: 'Video & metadata prepared in YouTube Studio dialog; review checks & visibility (Private/Draft) before publishing.'
    };
  } finally {
    await chrome.antigem.automation({ tabId: tab.id, busy: false }).catch(() => {});
  }
}

async function handlePostComment(args) {
  if (typeof args?.comment !== 'string' || !args.comment.trim()) {
    throw new Error('comment is required');
  }
  const tab = await findTab(['youtube.com', 'm.youtube.com'], 'https://www.youtube.com/', false, args?.tab_id);
  await chrome.antigem.automation({ tabId: tab.id, busy: true });
  try {
    await tapElement(tab.id, ['#placeholder-area', 'ytd-comment-simplebox-renderer #simplebox-placeholder']);
    await new Promise((r) => setTimeout(r, 500));

    const [filled] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      world: 'MAIN',
      args: [args.comment.trim()],
      func: (txt) => {
        const box = document.querySelector('#contenteditable-root[contenteditable="true"], textarea[placeholder*="comment" i]');
        if (!box) throw new Error('Comment input box not found (scroll down to comments or sign in)');
        box.scrollIntoView({ block: 'center' });
        box.focus();
        if (box.isContentEditable) {
          document.execCommand('insertText', false, txt);
        } else {
          box.value = txt;
          box.dispatchEvent(new Event('input', { bubbles: true }));
        }
        return { filled: true, length: txt.length };
      }
    });

    let submitted = false;
    if (args?.confirm_post === true) {
      await new Promise((r) => setTimeout(r, 400));
      submitted = Boolean(await tapElement(tab.id, ['#submit-button button', 'ytd-button-renderer#submit-button', 'button[aria-label*="Comment" i]']));
    }
    return { ok: true, tab_id: tab.id, ...filled.result, submitted };
  } finally {
    await chrome.antigem.automation({ tabId: tab.id, busy: false }).catch(() => {});
  }
}

async function handleSeoPack(args) {
  const action = args?.action;
  const storageKey = 'yt_seo_packs';
  const stored = await chrome.storage.local.get(storageKey);
  const packs = stored[storageKey] || {};

  if (action === 'list') {
    return { count: Object.keys(packs).length, projects: Object.keys(packs), packs };
  }
  if (typeof args?.project !== 'string' || !args.project.trim()) {
    throw new Error('project is required for save, get, and delete');
  }
  const proj = args.project.trim();
  if (action === 'get') {
    return { project: proj, exists: Boolean(packs[proj]), pack: packs[proj] || null };
  }
  if (action === 'save') {
    if (!args?.pack || typeof args.pack !== 'object') {
      throw new Error('pack object is required for save');
    }
    packs[proj] = { ...args.pack, updated_at: new Date().toISOString() };
    await chrome.storage.local.set({ [storageKey]: packs });
    return { ok: true, project: proj, pack: packs[proj] };
  }
  if (action === 'delete') {
    delete packs[proj];
    await chrome.storage.local.set({ [storageKey]: packs });
    return { ok: true, deleted: proj };
  }
  throw new Error(`Unknown action: ${action}`);
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    const args = message.args || {};
    switch (message.tool) {
      case 'yt_studio_status':
        return await handleStudioStatus(args);
      case 'yt_extract_video_intel':
        return await handleExtractVideoIntel(args);
      case 'yt_studio_upload_video':
        return await handleStudioUploadVideo(args);
      case 'yt_studio_post_comment':
        return await handlePostComment(args);
      case 'yt_seo_pack':
        return await handleSeoPack(args);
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
