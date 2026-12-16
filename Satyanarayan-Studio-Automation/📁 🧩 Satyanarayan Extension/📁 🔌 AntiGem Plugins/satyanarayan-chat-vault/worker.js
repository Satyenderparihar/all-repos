const VAULT_STORAGE_KEY = 'chat_vault_v1';
const VAULT_DIR = '~/chat-vault';
const VAULT_JSON_PATH = '~/chat-vault/vault.json';
const VAULT_INDEX_PATH = '~/chat-vault/INDEX.md';
const VAULT_EXPORTS_DIR = '~/chat-vault/exports';
const AGY_BRAIN_DIR = '~/.gemini/antigravity-cli/brain';
const CLAUDE_PROJECTS_DIR = '~/.claude/projects';
const MAX_TRANSCRIPT_BYTES = 5 * 1024 * 1024;
const MAX_SNIPPET_SCAN_BYTES = 2 * 1024 * 1024;
const VALID_STATUSES = new Set(['active', 'archived', 'pinned']);
const VALID_AGENTS = new Set(['agy', 'claude', 'opencode', 'codex', 'other']);

function assertChatId(value) {
  if (typeof value !== 'string') {
    throw new Error('chat_id must be a string');
  }
  const trimmed = value.trim();
  if (!/^[A-Za-z0-9._:-]{2,128}$/.test(trimmed)) {
    throw new Error('chat_id must match ^[A-Za-z0-9._:-]{2,128}$');
  }
  return trimmed;
}

function optionalString(value, label, maxLen = 500) {
  if (value === undefined) return undefined;
  if (typeof value !== 'string') {
    throw new Error(`${label} must be a string`);
  }
  const trimmed = value.trim();
  return trimmed.length > maxLen ? trimmed.slice(0, maxLen) : trimmed;
}

function normalizeTags(rawTags) {
  if (!Array.isArray(rawTags)) {
    throw new Error('tags must be an array of strings');
  }
  const seen = new Set();
  const clean = [];
  for (const item of rawTags) {
    if (typeof item !== 'string') throw new Error('each tag must be a string');
    const tag = item.trim().replace(/^#+/, '').slice(0, 48);
    if (!tag) continue;
    const key = tag.toLowerCase();
    if (!seen.has(key)) {
      seen.add(key);
      clean.push(tag);
    }
  }
  return clean;
}

function normalizeAgent(value) {
  if (value === undefined) return undefined;
  if (typeof value !== 'string') throw new Error('agent must be a string');
  const norm = value.trim().toLowerCase();
  if (!VALID_AGENTS.has(norm)) {
    return 'other';
  }
  return norm;
}

function slugify(text) {
  const slug = String(text || '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 48);
  return slug || 'chat';
}

function stripAntigemMarkup(text) {
  return String(text || '')
    .replace(/<antigem-expansion[\s\S]*?<\/antigem-expansion>/gi, '')
    .replace(/<ADDITIONAL_METADATA>[\s\S]*?<\/ADDITIONAL_METADATA>/gi, '')
    .replace(/<USER_SETTINGS_CHANGE>[\s\S]*?<\/USER_SETTINGS_CHANGE>/gi, '')
    .replace(/<\/?USER_REQUEST>/gi, '')
    .trim();
}

function effectiveTitle(entry) {
  return entry.custom_title || entry.original_title || entry.detected_snippet || entry.chat_id;
}

function emptyVault() {
  return {
    version: 1,
    updated_at: new Date().toISOString(),
    chats: {}
  };
}

async function readTextSafe(path) {
  try {
    return await chrome.antigem.readFile({ path });
  } catch {
    return null;
  }
}

async function statSafe(path) {
  try {
    return await chrome.antigem.stat({ path });
  } catch {
    return null;
  }
}

async function listSafe(path, recursive = false) {
  try {
    return await chrome.antigem.listFiles({ path, recursive, limit: 1000 });
  } catch {
    return [];
  }
}

async function loadVault() {
  const stored = await chrome.storage.local.get(VAULT_STORAGE_KEY);
  const fromStorage = stored?.[VAULT_STORAGE_KEY];
  if (fromStorage && typeof fromStorage === 'object' && fromStorage.chats && typeof fromStorage.chats === 'object') {
    return fromStorage;
  }

  const diskRaw = await readTextSafe(VAULT_JSON_PATH);
  if (diskRaw) {
    try {
      const parsed = JSON.parse(diskRaw);
      if (parsed && typeof parsed === 'object' && parsed.chats && typeof parsed.chats === 'object') {
        await chrome.storage.local.set({ [VAULT_STORAGE_KEY]: parsed });
        return parsed;
      }
    } catch {
      // Ignore malformed disk fallback and start fresh
    }
  }
  return emptyVault();
}

function buildIndexMarkdown(vault) {
  const entries = Object.values(vault.chats || {});
  const groups = { pinned: [], active: [], archived: [] };
  for (const item of entries) {
    const st = VALID_STATUSES.has(item.status) ? item.status : 'active';
    groups[st].push(item);
  }
  for (const list of Object.values(groups)) {
    list.sort((a, b) => String(b.updated_at || '').localeCompare(String(a.updated_at || '')));
  }

  const lines = [
    '# Satyanarayan Chat Vault Index',
    '',
    `- Updated: ${vault.updated_at}`,
    `- Total: ${entries.length} (Pinned: ${groups.pinned.length}, Active: ${groups.active.length}, Archived: ${groups.archived.length})`,
    ''
  ];

  const sections = [
    ['Pinned Chats', groups.pinned],
    ['Active Chats', groups.active],
    ['Archived Chats', groups.archived]
  ];

  for (const [heading, items] of sections) {
    lines.push(`## ${heading} (${items.length})`);
    if (!items.length) {
      lines.push('_None_', '');
      continue;
    }
    for (const c of items) {
      const title = effectiveTitle(c);
      const meta = [
        c.agent || 'other',
        c.folder ? `folder:${c.folder}` : null,
        c.project ? `project:${c.project}` : null,
        Array.isArray(c.tags) && c.tags.length ? c.tags.map((t) => `#${t}`).join(' ') : null
      ].filter(Boolean).join(' | ');
      lines.push(`- **${title}** (\`${c.chat_id}\`) — ${meta}`);
      if (c.original_title && c.custom_title && c.original_title !== c.custom_title) {
        lines.push(`  - Original title: ${c.original_title}`);
      }
      if (c.note) {
        lines.push(`  - Note: ${c.note}`);
      }
      if (c.export_path) {
        lines.push(`  - Export: \`${c.export_path}\``);
      }
    }
    lines.push('');
  }
  return lines.join('\n');
}

async function persistVault(vault) {
  vault.updated_at = new Date().toISOString();
  await chrome.storage.local.set({ [VAULT_STORAGE_KEY]: vault });
  await chrome.antigem.writeFile({
    path: VAULT_JSON_PATH,
    data: JSON.stringify(vault, null, 2) + '\n'
  });
  await chrome.antigem.writeFile({
    path: VAULT_INDEX_PATH,
    data: buildIndexMarkdown(vault)
  });
}

function extractFirstUserSnippet(raw) {
  const lines = raw.split(/\r?\n/);
  for (let i = 0; i < Math.min(lines.length, 40); i += 1) {
    const line = lines[i].trim();
    if (!line) continue;
    try {
      const obj = JSON.parse(line);
      if (obj.type === 'USER_INPUT' && typeof obj.content === 'string') {
        const clean = stripAntigemMarkup(obj.content).replace(/\s+/g, ' ');
        if (clean) return clean.slice(0, 90);
      }
      if (obj.type === 'user' && obj.message?.content) {
        const txt = typeof obj.message.content === 'string'
          ? obj.message.content
          : Array.isArray(obj.message.content)
            ? obj.message.content.map((p) => p?.text || '').join(' ')
            : '';
        const clean = txt.replace(/\s+/g, ' ').trim();
        if (clean) return clean.slice(0, 90);
      }
    } catch {
      // Skip non-JSON line
    }
  }
  return '';
}

function summarizeCounts(vault) {
  let active = 0;
  let archived = 0;
  let pinned = 0;
  for (const item of Object.values(vault.chats || {})) {
    if (item.status === 'archived') archived += 1;
    else if (item.status === 'pinned') pinned += 1;
    else active += 1;
  }
  return {
    total_in_vault: active + archived + pinned,
    active_count: active,
    archived_count: archived,
    pinned_count: pinned
  };
}

function upsertDiscoveredChat(vault, incoming) {
  const now = new Date().toISOString();
  const existing = vault.chats[incoming.chat_id];
  if (!existing) {
    vault.chats[incoming.chat_id] = {
      chat_id: incoming.chat_id,
      custom_title: '',
      original_title: incoming.original_title || '',
      detected_snippet: incoming.detected_snippet || '',
      agent: incoming.agent || 'other',
      project: incoming.project || '',
      status: 'active',
      folder: '',
      tags: [],
      note: '',
      source_updated: incoming.source_updated || '',
      created_at: now,
      updated_at: now
    };
    return 'created';
  }

  let changed = false;
  if (incoming.original_title && incoming.original_title !== existing.original_title) {
    existing.original_title = incoming.original_title;
    changed = true;
  }
  if (incoming.detected_snippet && !existing.detected_snippet) {
    existing.detected_snippet = incoming.detected_snippet;
    changed = true;
  }
  if (incoming.agent && (!existing.agent || existing.agent === 'other')) {
    existing.agent = incoming.agent;
    changed = true;
  }
  if (incoming.project && !existing.project) {
    existing.project = incoming.project;
    changed = true;
  }
  if (incoming.source_updated && incoming.source_updated !== existing.source_updated) {
    existing.source_updated = incoming.source_updated;
    changed = true;
  }
  if (changed) existing.updated_at = now;
  return changed ? 'updated' : 'unchanged';
}

async function handleSyncScan(args) {
  const scanDisk = args?.scan_disk !== false;
  const vault = await loadVault();
  let newlyDiscovered = 0;
  let updated = 0;

  if (Array.isArray(args?.chats)) {
    for (const item of args.chats) {
      if (!item || typeof item !== 'object') continue;
      const chatId = assertChatId(item.id);
      const outcome = upsertDiscoveredChat(vault, {
        chat_id: chatId,
        original_title: optionalString(item.title, 'chats[].title', 200) || '',
        agent: normalizeAgent(item.agent),
        project: optionalString(item.project, 'chats[].project', 120) || '',
        source_updated: optionalString(item.updated, 'chats[].updated', 80) || ''
      });
      if (outcome === 'created') newlyDiscovered += 1;
      else if (outcome === 'updated') updated += 1;
    }
  }

  if (scanDisk) {
    const brainDirs = await listSafe(AGY_BRAIN_DIR, false);
    for (const dir of brainDirs) {
      if (!dir.isDirectory || dir.name.startsWith('.')) continue;
      if (!/^[A-Za-z0-9._:-]{2,128}$/.test(dir.name)) continue;
      const tPath = `${AGY_BRAIN_DIR}/${dir.name}/.system_generated/logs/transcript.jsonl`;
      const st = await statSafe(tPath);
      if (!st || !st.isFile) continue;

      let snippet = '';
      if (!vault.chats[dir.name]?.detected_snippet && st.size <= MAX_SNIPPET_SCAN_BYTES) {
        const raw = await readTextSafe(tPath);
        if (raw) snippet = extractFirstUserSnippet(raw);
      }
      const outcome = upsertDiscoveredChat(vault, {
        chat_id: dir.name,
        detected_snippet: snippet,
        agent: 'agy',
        source_updated: st.modified ? new Date(st.modified).toISOString() : ''
      });
      if (outcome === 'created') newlyDiscovered += 1;
      else if (outcome === 'updated') updated += 1;
    }

    const claudeEntries = await listSafe(CLAUDE_PROJECTS_DIR, true);
    for (const entry of claudeEntries) {
      if (!entry.isFile || !entry.name.endsWith('.jsonl')) continue;
      const base = entry.name.slice(0, -6);
      if (!/^[A-Za-z0-9._:-]{2,128}$/.test(base)) continue;
      let snippet = '';
      if (!vault.chats[base]?.detected_snippet && entry.size <= MAX_SNIPPET_SCAN_BYTES) {
        const raw = await readTextSafe(entry.path);
        if (raw) snippet = extractFirstUserSnippet(raw);
      }
      const outcome = upsertDiscoveredChat(vault, {
        chat_id: base,
        detected_snippet: snippet,
        agent: 'claude',
        source_updated: entry.modified ? new Date(entry.modified).toISOString() : ''
      });
      if (outcome === 'created') newlyDiscovered += 1;
      else if (outcome === 'updated') updated += 1;
    }
  }

  await persistVault(vault);
  return {
    ok: true,
    newly_discovered: newlyDiscovered,
    updated,
    vault_json: VAULT_JSON_PATH,
    index_md: VAULT_INDEX_PATH,
    ...summarizeCounts(vault)
  };
}

async function handleSave(args) {
  const chatId = assertChatId(args?.chat_id);
  const customTitle = optionalString(args?.custom_title, 'custom_title', 200);
  const originalTitle = optionalString(args?.original_title, 'original_title', 200);
  const agent = normalizeAgent(args?.agent);
  const project = optionalString(args?.project, 'project', 120);
  const folder = optionalString(args?.folder, 'folder', 80);
  const note = optionalString(args?.note, 'note', 1000);
  const tags = args?.tags !== undefined ? normalizeTags(args.tags) : undefined;

  let status;
  if (args?.status !== undefined) {
    if (typeof args.status !== 'string' || !VALID_STATUSES.has(args.status.trim().toLowerCase())) {
      throw new Error('status must be one of: active, archived, pinned');
    }
    status = args.status.trim().toLowerCase();
  }

  const vault = await loadVault();
  const now = new Date().toISOString();
  const prev = vault.chats[chatId] || {
    chat_id: chatId,
    custom_title: '',
    original_title: '',
    detected_snippet: '',
    agent: 'other',
    project: '',
    status: 'active',
    folder: '',
    tags: [],
    note: '',
    created_at: now
  };

  const next = {
    ...prev,
    ...(customTitle !== undefined ? { custom_title: customTitle } : {}),
    ...(originalTitle !== undefined ? { original_title: originalTitle } : {}),
    ...(agent !== undefined ? { agent } : {}),
    ...(project !== undefined ? { project } : {}),
    ...(status !== undefined ? { status } : {}),
    ...(folder !== undefined ? { folder } : {}),
    ...(tags !== undefined ? { tags } : {}),
    ...(note !== undefined ? { note } : {}),
    updated_at: now
  };

  vault.chats[chatId] = next;
  await persistVault(vault);

  return {
    ok: true,
    effective_title: effectiveTitle(next),
    chat: next,
    index_md: VAULT_INDEX_PATH,
    ...summarizeCounts(vault)
  };
}

async function handleList(args) {
  const statusFilter = args?.status ? String(args.status).trim().toLowerCase() : 'all';
  if (statusFilter !== 'all' && !VALID_STATUSES.has(statusFilter)) {
    throw new Error('status must be one of: all, active, archived, pinned');
  }
  const agentFilter = args?.agent !== undefined ? normalizeAgent(args.agent) : null;
  const folderFilter = optionalString(args?.folder, 'folder', 80)?.toLowerCase() || null;
  const tagFilter = optionalString(args?.tag, 'tag', 48)?.replace(/^#+/, '').toLowerCase() || null;
  const query = optionalString(args?.query, 'query', 160)?.toLowerCase() || null;
  const limit = Number.isInteger(args?.limit) ? Math.min(Math.max(args.limit, 1), 100) : 25;

  const vault = await loadVault();
  const filtered = Object.values(vault.chats || {}).filter((item) => {
    const st = VALID_STATUSES.has(item.status) ? item.status : 'active';
    if (statusFilter !== 'all' && st !== statusFilter) return false;
    if (agentFilter && item.agent !== agentFilter) return false;
    if (folderFilter && String(item.folder || '').toLowerCase() !== folderFilter) return false;
    if (tagFilter && !(item.tags || []).some((t) => String(t).toLowerCase() === tagFilter)) return false;
    if (query) {
      const hay = [
        item.custom_title,
        item.original_title,
        item.detected_snippet,
        item.note,
        item.folder,
        item.project,
        item.chat_id,
        ...(item.tags || [])
      ].filter(Boolean).join(' ').toLowerCase();
      if (!hay.includes(query)) return false;
    }
    return true;
  });

  filtered.sort((a, b) => {
    const rank = (s) => (s === 'pinned' ? 0 : s === 'active' ? 1 : 2);
    const diff = rank(a.status) - rank(b.status);
    if (diff !== 0) return diff;
    return String(b.updated_at || '').localeCompare(String(a.updated_at || ''));
  });

  return {
    ok: true,
    matched: filtered.length,
    returned: Math.min(filtered.length, limit),
    chats: filtered.slice(0, limit).map((item) => ({
      ...item,
      effective_title: effectiveTitle(item)
    })),
    ...summarizeCounts(vault)
  };
}

async function findTranscriptFile(chatId) {
  const agyPath = `${AGY_BRAIN_DIR}/${chatId}/.system_generated/logs/transcript.jsonl`;
  const agyStat = await statSafe(agyPath);
  if (agyStat && agyStat.isFile) return { path: agyPath, size: agyStat.size, kind: 'agy' };

  const claudeEntries = await listSafe(CLAUDE_PROJECTS_DIR, true);
  for (const entry of claudeEntries) {
    if (entry.isFile && entry.name === `${chatId}.jsonl`) {
      return { path: entry.path, size: entry.size, kind: 'claude' };
    }
  }
  return null;
}

function parseTranscriptTurns(raw) {
  const turns = [];
  for (const line of raw.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    let obj;
    try {
      obj = JSON.parse(trimmed);
    } catch {
      continue;
    }

    if (obj.type === 'USER_INPUT' && typeof obj.content === 'string') {
      const text = stripAntigemMarkup(obj.content);
      if (text) turns.push({ role: 'user', time: obj.created_at || '', text });
    } else if (obj.type === 'PLANNER_RESPONSE' && typeof obj.content === 'string' && obj.content.trim()) {
      turns.push({ role: 'assistant', time: obj.created_at || '', text: obj.content.trim() });
    } else if ((obj.type === 'user' || obj.type === 'assistant') && obj.message?.content) {
      const content = obj.message.content;
      const text = typeof content === 'string'
        ? content.trim()
        : Array.isArray(content)
          ? content.filter((p) => p?.type === 'text' && p.text).map((p) => p.text).join('\n').trim()
          : '';
      if (text) turns.push({ role: obj.type, time: obj.timestamp || '', text });
    }
  }
  return turns;
}

async function handleExportMarkdown(args) {
  const chatId = assertChatId(args?.chat_id);
  const archiveAfter = args?.archive_after_export === true;
  const vault = await loadVault();
  const entry = vault.chats[chatId] || {
    chat_id: chatId,
    custom_title: '',
    original_title: '',
    detected_snippet: '',
    agent: 'other',
    project: '',
    status: 'active',
    folder: '',
    tags: [],
    note: '',
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString()
  };

  let turns = [];
  let sourceRef = 'provided_messages';
  const fileInfo = await findTranscriptFile(chatId);

  if (fileInfo) {
    if (fileInfo.size > MAX_TRANSCRIPT_BYTES) {
      throw new Error(`Transcript file exceeds 5 MiB safety limit (${fileInfo.size} bytes). Pass summarized messages[] instead.`);
    }
    const raw = await readTextSafe(fileInfo.path);
    if (raw) {
      turns = parseTranscriptTurns(raw);
      sourceRef = fileInfo.path;
      if (entry.agent === 'other') entry.agent = fileInfo.kind;
    }
  } else if (Array.isArray(args?.messages)) {
    turns = args.messages
      .filter((m) => m && typeof m.text === 'string' && m.text.trim())
      .map((m) => ({
        role: String(m.role || 'message'),
        time: String(m.time || ''),
        text: m.text.trim()
      }));
  } else {
    throw new Error(`No local transcript found for ${chatId} and no messages[] provided`);
  }

  const title = effectiveTitle(entry);
  const shortId = chatId.replace(/[^A-Za-z0-9_-]/g, '').slice(0, 8) || 'chat';
  const exportPath = `${VAULT_EXPORTS_DIR}/${slugify(title)}_${shortId}.md`;

  const md = [
    `# ${title}`,
    '',
    `- **Chat ID:** \`${chatId}\``,
    `- **Agent:** ${entry.agent || 'other'}`,
    `- **Status:** ${archiveAfter ? 'archived' : (entry.status || 'active')}`,
    entry.folder ? `- **Folder:** ${entry.folder}` : null,
    entry.project ? `- **Project:** ${entry.project}` : null,
    entry.tags?.length ? `- **Tags:** ${entry.tags.map((t) => `#${t}`).join(' ')}` : null,
    entry.note ? `- **Note:** ${entry.note}` : null,
    `- **Exported At:** ${new Date().toISOString()}`,
    `- **Source:** \`${sourceRef}\``,
    '',
    '---',
    ''
  ].filter((l) => l !== null);

  for (const turn of turns) {
    const label = turn.role === 'user' ? 'User' : turn.role === 'assistant' ? 'Assistant' : turn.role;
    md.push(`### ${label}${turn.time ? ` (${turn.time})` : ''}`, '', turn.text, '');
  }

  await chrome.antigem.writeFile({
    path: exportPath,
    data: md.join('\n')
  });

  entry.export_path = exportPath;
  if (archiveAfter) entry.status = 'archived';
  entry.updated_at = new Date().toISOString();
  vault.chats[chatId] = entry;
  await persistVault(vault);

  return {
    ok: true,
    chat_id: chatId,
    effective_title: title,
    status: entry.status,
    turns_exported: turns.length,
    export_path: exportPath
  };
}

async function handleRemove(args) {
  const chatId = assertChatId(args?.chat_id);
  const vault = await loadVault();
  const existed = Boolean(vault.chats[chatId]);
  if (existed) {
    delete vault.chats[chatId];
    await persistVault(vault);
  }
  return {
    ok: true,
    chat_id: chatId,
    removed: existed,
    ...summarizeCounts(vault)
  };
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    const args = message.args || {};
    switch (message.tool) {
      case 'chat_vault_sync_scan':
        return await handleSyncScan(args);
      case 'chat_vault_save':
        return await handleSave(args);
      case 'chat_vault_list':
        return await handleList(args);
      case 'chat_vault_export_markdown':
        return await handleExportMarkdown(args);
      case 'chat_vault_remove':
        return await handleRemove(args);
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
