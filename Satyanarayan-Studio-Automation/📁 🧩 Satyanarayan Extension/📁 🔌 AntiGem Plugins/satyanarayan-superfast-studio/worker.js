const STUDIO_ROOT = '~/projects/satyanarayan-mobile-studio';
const PLUGINS_ROOT = '~/projects/antigem-plugins';
const PROJECTS_DIR = `${STUDIO_ROOT}/📁 🎬 Projects`;
const SDCARD_EXPORT_ROOT = '/storage/emulated/0/Satyanarayan_Studio';
const CACHE_PATH = `${STUDIO_ROOT}/.studio_cache.json`;
const WORK_MEMORY_PATH = `${STUDIO_ROOT}/📁 💾 Persistent Memory/user_work_memory.json`;
const FAST_INDEX_PATH = '~/.gemini/config/skills_fast_index.json';
const FLOW_GUARD_PATH = '~/.satyanarayan_flow_guard.json';

const RULE_DOCS = {
  rules: '~/.gemini/config/rules/PERSISTENT_USER_RULES.md',
  gemini: '~/.gemini/config/GEMINI.md',
  creative: '~/.gemini/config/rules/CREATIVE_DIRECTOR.md',
  engine: '~/.gemini/config/rules/ENGINE_V2.md',
  crime: '~/.gemini/config/rules/CRIME_DOCUMENTARY_STANDARD.md',
  character: '~/.gemini/config/rules/CHARACTER_MODE.md'
};

const PIPELINE_ARTIFACTS = [
  { key: 'LINES.tsv', sub: '📝 Script & Project Files' },
  { key: 'VO.wav', sub: '🎵 Audio' },
  { key: 'VO.tsv', sub: '📝 Script & Project Files' },
  { key: 'WORDS.tsv', sub: '📝 Script & Project Files' },
  { key: 'PLAN.md', sub: '📝 Script & Project Files' },
  { key: 'PROMPTS.md', sub: '📝 Script & Project Files' },
  { key: 'SHOTS.json', sub: '📝 Script & Project Files' },
  { key: 'ELEMENTS.tsv', sub: '📝 Script & Project Files' },
  { key: 'EDIT.json', sub: '📝 Script & Project Files' },
  { key: 'cues.tsv', sub: '📝 Script & Project Files' },
  { key: 'mix.wav', sub: '🎵 Audio' },
  { key: 'master.mp4', sub: '🎬 Video' }
];

const READABLE_PROJECT_FILES = {
  'LINES.tsv': '📝 Script & Project Files',
  'VO.tsv': '📝 Script & Project Files',
  'WORDS.tsv': '📝 Script & Project Files',
  'PLAN.md': '📝 Script & Project Files',
  'PROMPTS.md': '📝 Script & Project Files',
  'SHOTS.json': '📝 Script & Project Files',
  'ELEMENTS.tsv': '📝 Script & Project Files',
  'EDIT.json': '📝 Script & Project Files',
  'cues.tsv': '📝 Script & Project Files'
};

function sanitizeProjectName(name) {
  if (typeof name !== 'string' || !name.trim()) {
    throw new Error('project must be a non-empty string');
  }
  const clean = name.trim();
  if (clean.includes('/') || clean.includes('\\') || clean === '.' || clean === '..' || clean.includes('..')) {
    throw new Error('project must be a folder name without slashes or ..');
  }
  return clean;
}

async function readJsonSafe(path) {
  try {
    const raw = await chrome.antigem.readFile({ path });
    return { ok: true, data: JSON.parse(raw) };
  } catch (err) {
    return { ok: false, error: err?.message || String(err) };
  }
}

async function listSafe(path) {
  try {
    return await chrome.antigem.listFiles({ path, recursive: false, limit: 200 });
  } catch {
    return [];
  }
}

async function assertProjectExists(safeName) {
  const projPath = `${PROJECTS_DIR}/${safeName}`;
  const st = await chrome.antigem.stat({ path: projPath }).catch(() => null);
  if (!st || st.isFile) {
    throw new Error(`Project folder not found: ${safeName}`);
  }
  return projPath;
}

async function inspectProject(projectName) {
  const safeName = sanitizeProjectName(projectName);
  const projPath = await assertProjectExists(safeName);
  const rootEntries = await listSafe(projPath);
  const rootNames = new Set(rootEntries.map((e) => e.name));
  const subMaps = {};
  const wantedSubs = ['📝 Script & Project Files', '🎵 Audio', '🎬 Video', '🖼️ Thumbnails', '🎨 Assets'];
  await Promise.all(
    wantedSubs.map(async (sub) => {
      if (rootNames.has(sub)) {
        subMaps[sub] = await listSafe(`${projPath}/${sub}`);
      } else {
        subMaps[sub] = [];
      }
    })
  );

  const present = {};
  for (const art of PIPELINE_ARTIFACTS) {
    const inSub = (subMaps[art.sub] || []).some((e) => e.name === art.key);
    const inRoot = rootNames.has(art.key);
    present[art.key] = inSub || inRoot;
  }

  const videoFiles = (subMaps['🎬 Video'] || [])
    .filter((e) => e.isFile && e.name.toLowerCase().endsWith('.mp4'))
    .map((e) => ({ name: e.name, size_mb: +(e.size / (1024 * 1024)).toFixed(2), path: e.path }));

  const thumbFiles = (subMaps['🖼️ Thumbnails'] || [])
    .filter((e) => e.isFile)
    .map((e) => e.name);

  let nextStep = 'write LINES.tsv -> run python studio.py voice';
  if (videoFiles.length > 0 || present['master.mp4']) {
    nextStep = thumbFiles.length > 0
      ? 'completed (video + thumbnails ready)'
      : 'video rendered -> generate thumbnails (`python studio.py thumb`)';
  } else if (present['EDIT.json'] && present['mix.wav']) {
    nextStep = 'run `python studio.py check && python studio.py render`';
  } else if (present['EDIT.json']) {
    nextStep = 'run `python studio.py check && python studio.py mix`';
  } else if (present['ELEMENTS.tsv']) {
    nextStep = 'generate/key assets (`generate` -> `key`) and write `EDIT.json`';
  } else if (present['SHOTS.json']) {
    nextStep = 'run `python studio.py prompts` -> `generate`';
  } else if (present['VO.wav'] && present['WORDS.tsv']) {
    nextStep = 'run `python studio.py plan` and write `SHOTS.json`';
  } else if (present['LINES.tsv']) {
    nextStep = 'run `python studio.py voice`';
  }

  return {
    project: safeName,
    artifacts: present,
    videos: videoFiles,
    thumbnails_count: thumbFiles.length,
    next_step: nextStep
  };
}

async function handlePulse() {
  const [cacheRes, memRes, guardRes, idxRes, projEntries, localPrefs] = await Promise.all([
    readJsonSafe(CACHE_PATH),
    readJsonSafe(WORK_MEMORY_PATH),
    readJsonSafe(FLOW_GUARD_PATH),
    readJsonSafe(FAST_INDEX_PATH),
    listSafe(PROJECTS_DIR),
    chrome.storage.local.get(null)
  ]);

  const projects = projEntries
    .filter((e) => e.isDirectory && !e.name.startsWith('.'))
    .map((e) => e.name)
    .sort();

  const cache = cacheRes.ok ? cacheRes.data : {};
  const idx = idxRes.ok ? idxRes.data : {};

  return {
    studio: cache.studio_name || 'Satyanarayan Studio Automation',
    creator: cache.creator || 'Satyanarayan Verma',
    cache_generated_at: cache.cache_generated_at || null,
    git: cache.git || null,
    last_session_title: cache.last_session_actions?.title || null,
    style_engines_count: cache.style_engines_count || null,
    projects_count: projects.length,
    projects,
    character_sheets: idx.character_sheets || {},
    skills_indexed: Object.keys(idx.skills_lookup || {}).length,
    flow_guard: guardRes.ok ? guardRes.data : { note: 'not initialized' },
    work_memory: memRes.ok ? memRes.data : null,
    plugin_memory: localPrefs
  };
}

async function handleProjectStatus(args) {
  if (args?.project !== undefined) {
    return await inspectProject(args.project);
  }
  const entries = await listSafe(PROJECTS_DIR);
  const dirs = entries.filter((e) => e.isDirectory && !e.name.startsWith('.')).map((e) => e.name).sort();
  const summaries = [];
  for (const d of dirs) {
    try {
      summaries.push(await inspectProject(d));
    } catch (err) {
      summaries.push({ project: d, error: err?.message || String(err) });
    }
  }
  return { projects_count: summaries.length, projects: summaries };
}

async function handleProjectRead(args) {
  const safeName = sanitizeProjectName(args?.project);
  const file = args?.file;
  const sub = READABLE_PROJECT_FILES[file];
  if (!sub) {
    throw new Error(`Unsupported file: ${file}`);
  }
  const projPath = await assertProjectExists(safeName);
  const candidates = [`${projPath}/${sub}/${file}`, `${projPath}/${file}`];
  let content = null;
  let usedPath = null;
  for (const p of candidates) {
    try {
      content = await chrome.antigem.readFile({ path: p });
      usedPath = p;
      break;
    } catch {
      // try next candidate
    }
  }
  if (content === null) {
    throw new Error(`${file} not found in project ${safeName}`);
  }
  const limit = Number.isInteger(args?.limit) ? Math.min(Math.max(args.limit, 200), 20000) : 8000;
  return {
    project: safeName,
    file,
    path: usedPath,
    total_characters: content.length,
    truncated: content.length > limit,
    content: content.slice(0, limit)
  };
}

async function handleProjectWrite(args) {
  const safeName = sanitizeProjectName(args?.project);
  const file = args?.file;
  if (!['LINES.tsv', 'SHOTS.json', 'EDIT.json', 'cues.tsv'].includes(file)) {
    throw new Error(`Unsupported writable file: ${file}`);
  }
  if (typeof args?.content !== 'string' || !args.content.trim()) {
    throw new Error('content must be a non-empty string');
  }

  let normalized = args.content;
  if (file.endsWith('.json')) {
    const parsed = JSON.parse(normalized);
    normalized = JSON.stringify(parsed, null, 2) + '\n';
  } else {
    const lines = normalized.trim().split(/\r?\n/);
    if (lines.length < 2 || !lines[0].includes('\t')) {
      throw new Error(`${file} must be tab-separated with a header row and at least 1 data row`);
    }
    normalized = lines.join('\n') + '\n';
  }

  const projPath = await assertProjectExists(safeName);
  const targetPath = `${projPath}/📝 Script & Project Files/${file}`;
  const written = await chrome.antigem.writeFile({ path: targetPath, data: normalized });
  return {
    ok: true,
    project: safeName,
    file,
    path: written.path,
    bytes: normalized.length
  };
}

async function handleExportSdcard(args) {
  const safeName = sanitizeProjectName(args?.project);
  const projPath = await assertProjectExists(safeName);
  const destRoot = `${SDCARD_EXPORT_ROOT}/${safeName}`;

  const mapping = [
    { srcSub: '🎬 Video', dstSub: '01_Video' },
    { srcSub: '🖼️ Thumbnails', dstSub: '02_Thumbnails' },
    { srcSub: '🎵 Audio', dstSub: '03_Audio' },
    { srcSub: '📝 Script & Project Files', dstSub: '05_Script_and_Project_Files' }
  ];

  const exported = [];
  for (const m of mapping) {
    const items = await listSafe(`${projPath}/${m.srcSub}`);
    for (const item of items) {
      if (!item.isFile || item.name.startsWith('.')) continue;
      const to = `${destRoot}/${m.dstSub}/${item.name}`;
      const res = await chrome.antigem.copyFile({ from: item.path, to });
      exported.push(res.path);
    }
  }

  if (!exported.length) {
    throw new Error(`No exportable files found in ${safeName}`);
  }
  return {
    ok: true,
    project: safeName,
    destination: destRoot,
    exported_count: exported.length,
    files: exported
  };
}

async function handleSkillLookup(args) {
  const idxRes = await readJsonSafe(FAST_INDEX_PATH);
  if (!idxRes.ok) {
    throw new Error(`Could not read skills_fast_index.json: ${idxRes.error}`);
  }
  const idx = idxRes.data;
  const query = typeof args?.query === 'string' ? args.query.trim().toLowerCase() : '';
  const catFilter = typeof args?.category === 'string' ? args.category.trim().toLowerCase() : '';
  const limit = Number.isInteger(args?.limit) ? Math.min(Math.max(args.limit, 1), 50) : 20;

  const lookup = idx.skills_lookup || {};
  const matches = [];
  for (const [name, info] of Object.entries(lookup)) {
    const cat = String(info?.category || '');
    if (catFilter && !cat.toLowerCase().includes(catFilter)) continue;
    const scriptsText = Array.isArray(info?.scripts) ? info.scripts.join(' ').toLowerCase() : '';
    if (query && !name.toLowerCase().includes(query) && !cat.toLowerCase().includes(query) && !scriptsText.includes(query)) {
      continue;
    }
    matches.push({
      name,
      category: cat,
      local_dir: info?.local_dir || '',
      scripts: info?.scripts || []
    });
    if (matches.length >= limit) break;
  }

  return {
    last_updated: idx.last_updated || null,
    total_indexed: Object.keys(lookup).length,
    returned: matches.length,
    categories: Object.keys(idx.categories || {}),
    character_sheets: idx.character_sheets || {},
    matches
  };
}

async function handleRuleRead(args) {
  const docKey = args?.doc || 'rules';
  const filePath = RULE_DOCS[docKey];
  if (!filePath) {
    throw new Error(`Unknown doc: ${docKey}. Allowed: ${Object.keys(RULE_DOCS).join(', ')}`);
  }
  const content = await chrome.antigem.readFile({ path: filePath });
  const query = typeof args?.query === 'string' ? args.query.trim().toLowerCase() : '';

  if (query) {
    const sections = content.split(/\n(?=##\s)/);
    const hits = sections.filter((s) => s.toLowerCase().includes(query));
    const joined = hits.join('\n\n---\n\n');
    const limit = Number.isInteger(args?.limit) ? Math.min(Math.max(args.limit, 200), 12000) : 4000;
    return {
      doc: docKey,
      path: filePath,
      query,
      matched_sections: hits.length,
      truncated: joined.length > limit,
      content: joined.slice(0, limit)
    };
  }

  const offset = Number.isInteger(args?.offset) && args.offset >= 0 ? args.offset : 0;
  const limit = Number.isInteger(args?.limit) ? Math.min(Math.max(args.limit, 200), 12000) : 4000;
  const slice = content.slice(offset, offset + limit);
  const nextOffset = offset + slice.length < content.length ? offset + slice.length : null;
  return {
    doc: docKey,
    path: filePath,
    total_characters: content.length,
    offset,
    next_offset: nextOffset,
    content: slice
  };
}

async function readGitRef(repoRoot, refPath) {
  try {
    return (await chrome.antigem.readFile({ path: `${repoRoot}/.git/${refPath}` })).trim();
  } catch {
    try {
      const packed = await chrome.antigem.readFile({ path: `${repoRoot}/.git/packed-refs` });
      for (const line of packed.split('\n')) {
        const trimmed = line.trim();
        if (!trimmed || trimmed.startsWith('#') || trimmed.startsWith('^')) continue;
        const [sha, ref] = trimmed.split(/\s+/);
        if (ref === refPath) return sha;
      }
    } catch {
      return null;
    }
    return null;
  }
}

async function readLocalHeadCommit(repoRoot) {
  const headText = (await chrome.antigem.readFile({ path: `${repoRoot}/.git/HEAD` })).trim();
  if (!headText.startsWith('ref: ')) {
    return { branch: 'DETACHED', sha: headText, origin_tracking_sha: null };
  }
  const refPath = headText.slice(5).trim();
  const branch = refPath.replace(/^refs\/heads\//, '');
  const sha = await readGitRef(repoRoot, refPath);
  if (!sha) {
    throw new Error(`Could not resolve ref ${refPath}`);
  }
  const originTrackingSha = await readGitRef(repoRoot, `refs/remotes/origin/${branch}`);
  return { branch, sha, origin_tracking_sha: originTrackingSha };
}

async function checkRepoParity(label, repoRoot, ghSlug) {
  let local = null;
  let localError = null;
  try {
    local = await readLocalHeadCommit(repoRoot);
  } catch (err) {
    localError = err?.message || String(err);
  }

  let remote = null;
  let remoteNote = null;
  try {
    const branch = local?.branch && local.branch !== 'DETACHED' ? local.branch : 'main';
    const resp = await fetch(`https://api.github.com/repos/${ghSlug}/commits/${encodeURIComponent(branch)}`, {
      headers: {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'AntiGem-Satyanarayan-Superfast-Studio'
      }
    });
    if (resp.status === 404) {
      remoteNote = 'Private repo (GitHub REST API requires auth; checked local origin tracking ref instead)';
    } else if (!resp.ok) {
      remoteNote = `GitHub API HTTP ${resp.status}`;
    } else {
      const data = await resp.json();
      remote = {
        sha: data.sha,
        message: (data.commit?.message || '').split('\n')[0],
        date: data.commit?.author?.date || null
      };
    }
  } catch (err) {
    remoteNote = err?.message || String(err);
  }

  let status = 'UNKNOWN';
  if (local?.sha && remote?.sha) {
    status = local.sha === remote.sha ? 'IN_SYNC' : 'NEEDS_SYNC';
  } else if (local?.sha && local?.origin_tracking_sha) {
    status = local.sha === local.origin_tracking_sha
      ? 'IN_SYNC_WITH_ORIGIN_REF'
      : 'LOCAL_CHANGES_NEED_PUSH';
  }

  return {
    name: label,
    repo: ghSlug,
    status,
    local,
    local_error: localError,
    remote,
    remote_note: remoteNote
  };
}

async function handleGithubParity(args) {
  const target = args?.repo || 'all';
  const checks = [];
  if (target === 'all' || target === 'studio') {
    checks.push(checkRepoParity('studio', STUDIO_ROOT, 'Satyenderparihar/Satyanarayan-Studio-Automation'));
  }
  if (target === 'all' || target === 'plugins') {
    checks.push(checkRepoParity('plugins', PLUGINS_ROOT, 'Satyenderparihar/antigem-plugins'));
  }
  if (!checks.length) {
    throw new Error(`Invalid repo filter: ${target}`);
  }
  const results = await Promise.all(checks);
  return { checked_at: new Date().toISOString(), repositories: results };
}

async function handleMediaInspect(args) {
  if (typeof args?.path !== 'string' || !args.path.trim()) {
    throw new Error('path is required');
  }
  const path = args.path.trim();
  const info = await chrome.antigem.mediaInfo({ path });
  const result = { path, duration_seconds: info.duration };

  if (args.extract_frame === true) {
    const frameOpts = { path };
    if (typeof args.at_seconds === 'number') {
      frameOpts.at_seconds = args.at_seconds;
    }
    const frame = await chrome.antigem.mediaFrame(frameOpts);
    result.frame_png = frame.path;
  }
  return result;
}

async function resolveTargetTab(tabId) {
  if (Number.isInteger(tabId)) {
    return await chrome.tabs.get(tabId);
  }
  const active = await chrome.tabs.query({ active: true });
  if (active.length) return active[0];
  const all = await chrome.tabs.query({});
  if (all.length) return all[0];
  throw new Error('No open browser tabs found');
}

async function waitForTabLoad(tabId, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    const t = await chrome.tabs.get(tabId);
    if (t.status === 'complete' && t.url && !t.url.startsWith('about:')) {
      return t;
    }
    await new Promise((r) => setTimeout(r, 400));
  }
  return await chrome.tabs.get(tabId);
}

async function handleWebExtractPage(args) {
  let tab = await resolveTargetTab(args?.tab_id);
  if (typeof args?.url === 'string' && args.url.trim()) {
    const targetUrl = args.url.trim();
    if (!/^https?:\/\//i.test(targetUrl)) {
      throw new Error('url must start with http:// or https://');
    }
    await chrome.tabs.update(tab.id, { url: targetUrl, active: true });
    tab = await waitForTabLoad(tab.id);
  }

  if (!tab.url || !/^https?:\/\//i.test(tab.url)) {
    throw new Error(`Active tab has no http/https page loaded (${tab.url || 'empty'})`);
  }

  const maxChars = Number.isInteger(args?.max_chars) ? Math.min(Math.max(args.max_chars, 500), 20000) : 8000;
  const [res] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    world: 'MAIN',
    args: [maxChars],
    func: (limit) => {
      const meta = document.querySelector('meta[name="description"]')?.content || '';
      const headings = Array.from(document.querySelectorAll('h1, h2, h3'))
        .map((h) => h.innerText.trim())
        .filter(Boolean)
        .slice(0, 20);
      const clone = document.body ? document.body.cloneNode(true) : null;
      if (clone) {
        clone.querySelectorAll('script, style, noscript, nav, footer, aside').forEach((el) => el.remove());
      }
      const cleanText = (clone ? clone.innerText : '').replace(/\n{3,}/g, '\n\n').trim();
      const links = Array.from(document.querySelectorAll('a[href]'))
        .map((a) => ({ text: (a.innerText || '').trim().slice(0, 80), href: a.href }))
        .filter((x) => x.href.startsWith('http') && x.text)
        .slice(0, 20);
      const media = Array.from(document.querySelectorAll('video[src], audio[src], img[src]'))
        .map((m) => ({ tag: m.tagName.toLowerCase(), src: m.currentSrc || m.src }))
        .filter((x) => x.src && x.src.startsWith('http'))
        .slice(0, 20);
      return {
        url: location.href,
        title: document.title,
        meta_description: meta,
        headings,
        total_text_chars: cleanText.length,
        text: cleanText.slice(0, limit),
        links,
        media
      };
    }
  });

  return { tab_id: tab.id, ...res.result };
}

async function handleWebAutomateAction(args) {
  const action = args?.action;
  const tab = await resolveTargetTab(args?.tab_id);
  if (!tab.url || !/^https?:\/\//i.test(tab.url)) {
    throw new Error(`Target tab must have an http/https page loaded (${tab.url || 'empty'})`);
  }

  if (action === 'inspect_controls') {
    const [res] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      world: 'MAIN',
      func: () => {
        const els = Array.from(document.querySelectorAll('button, a[role="button"], input, textarea, [contenteditable="true"], select'));
        return els.slice(0, 40).map((el) => {
          const r = el.getBoundingClientRect();
          return {
            tag: el.tagName.toLowerCase(),
            type: el.getAttribute('type') || null,
            role: el.getAttribute('role') || null,
            aria_label: el.getAttribute('aria-label') || null,
            placeholder: el.getAttribute('placeholder') || null,
            name: el.getAttribute('name') || null,
            id: el.id || null,
            text: (el.innerText || el.value || '').trim().slice(0, 60),
            visible: r.width > 0 && r.height > 0
          };
        });
      }
    });
    return { tab_id: tab.id, url: tab.url, controls: res.result };
  }

  await chrome.antigem.automation({ tabId: tab.id, busy: true });
  try {
    if (action === 'tap') {
      if (typeof args?.selector !== 'string' || !args.selector.trim()) {
        throw new Error('selector is required for action=tap');
      }
      const [pos] = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        world: 'MAIN',
        args: [args.selector.trim()],
        func: (sel) => {
          const el = document.querySelector(sel);
          if (!el) throw new Error(`Element not found: ${sel}`);
          el.scrollIntoView({ block: 'center', inline: 'center' });
          const r = el.getBoundingClientRect();
          if (r.width <= 0 || r.height <= 0) throw new Error(`Element is not visible: ${sel}`);
          const v = window.visualViewport;
          return {
            fx: Math.min(0.99, Math.max(0.01, (r.left + r.width / 2 - (v?.offsetLeft || 0)) / (v?.width || window.innerWidth))),
            fy: Math.min(0.99, Math.max(0.01, (r.top + r.height / 2 - (v?.offsetTop || 0)) / (v?.height || window.innerHeight))),
            label: (el.innerText || el.getAttribute('aria-label') || sel).trim().slice(0, 60)
          };
        }
      });
      await chrome.antigem.automation({ tabId: tab.id, tap: { fx: pos.result.fx, fy: pos.result.fy } });
      return { ok: true, action: 'tap', tab_id: tab.id, target: pos.result };
    }

    if (action === 'type') {
      if (typeof args?.selector !== 'string' || !args.selector.trim()) {
        throw new Error('selector is required for action=type');
      }
      if (typeof args?.text !== 'string') {
        throw new Error('text must be a string for action=type');
      }
      const [res] = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        world: 'MAIN',
        args: [args.selector.trim(), args.text],
        func: (sel, text) => {
          const el = document.querySelector(sel);
          if (!el) throw new Error(`Element not found: ${sel}`);
          el.scrollIntoView({ block: 'center' });
          el.focus();
          if (el.isContentEditable) {
            document.execCommand('selectAll', false, null);
            document.execCommand('insertText', false, text);
          } else {
            const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
            const setter = Object.getOwnPropertyDescriptor(proto, 'value')?.set;
            if (setter) setter.call(el, text);
            else el.value = text;
            el.dispatchEvent(new Event('input', { bubbles: true }));
            el.dispatchEvent(new Event('change', { bubbles: true }));
          }
          return { ok: true, tag: el.tagName.toLowerCase(), length: text.length };
        }
      });
      return { action: 'type', tab_id: tab.id, ...res.result };
    }

    if (action === 'upload') {
      if (!Array.isArray(args?.files) || !args.files.length) {
        throw new Error('files array (1-20 local paths) is required for action=upload');
      }
      const uploadOpts = { tabId: tab.id, files: args.files };
      if (typeof args?.selector === 'string' && args.selector.trim()) {
        uploadOpts.selector = args.selector.trim();
      }
      return await chrome.antigem.uploadFiles(uploadOpts);
    }

    throw new Error(`Unknown action: ${action}`);
  } finally {
    await chrome.antigem.automation({ tabId: tab.id, busy: false }).catch(() => {});
  }
}

async function handleMemory(args) {
  const action = args?.action;
  if (action === 'list') {
    return await chrome.storage.local.get(null);
  }
  if (typeof args?.key !== 'string' || !args.key.trim()) {
    throw new Error('key is required for get, set, and delete');
  }
  const key = args.key.trim();
  if (action === 'get') {
    const res = await chrome.storage.local.get(key);
    return { key, exists: Object.prototype.hasOwnProperty.call(res, key), value: res[key] ?? null };
  }
  if (action === 'set') {
    if (args.value === undefined) {
      throw new Error('value is required for set');
    }
    await chrome.storage.local.set({ [key]: args.value });
    return { ok: true, key, value: args.value };
  }
  if (action === 'delete') {
    await chrome.storage.local.remove(key);
    return { ok: true, deleted: key };
  }
  throw new Error(`Unknown action: ${action}`);
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    const args = message.args || {};
    switch (message.tool) {
      case 'studio_pulse':
        return await handlePulse();
      case 'studio_project_status':
        return await handleProjectStatus(args);
      case 'studio_project_read':
        return await handleProjectRead(args);
      case 'studio_project_write':
        return await handleProjectWrite(args);
      case 'studio_export_sdcard':
        return await handleExportSdcard(args);
      case 'studio_skill_lookup':
        return await handleSkillLookup(args);
      case 'studio_rule_read':
        return await handleRuleRead(args);
      case 'studio_github_parity':
        return await handleGithubParity(args);
      case 'studio_media_inspect':
        return await handleMediaInspect(args);
      case 'web_extract_page':
        return await handleWebExtractPage(args);
      case 'web_automate_action':
        return await handleWebAutomateAction(args);
      case 'studio_memory':
        return await handleMemory(args);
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
