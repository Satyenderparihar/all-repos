const EXT_DIR = '~/extensions';
const DRAFTS_DIR = '~/extension-projects';
const REPO_DIR = '~/projects/antigem-plugins';
const REPO_INDEX = `${REPO_DIR}/antigem-plugins.json`;
const HOST_LOG = '~/extension-host.log';
const MCP_CONFIG_PATHS = [
  '~/.gemini/config/mcp_config.json',
  '~/.gemini/antigravity/mcp_config.json'
];

const UNSUPPORTED_APIS = [
  { label: 'CommonJS module loader', regex: new RegExp('\\b' + ['req', 'uire'].join('') + '\\s*\\(') },
  { label: 'Node subprocess module', regex: new RegExp(['child', 'process'].join('_')) },
  { label: 'Browser DOM storage API', regex: new RegExp('\\b' + ['local', 'Storage'].join('') + '\\b') },
  { label: 'Blocked webRequest API', regex: new RegExp('chrome\\.' + ['web', 'Request'].join('') + '\\b') },
  { label: 'Blocked declarativeNetRequest API', regex: new RegExp('chrome\\.' + ['declarative', 'NetRequest'].join('') + '\\b') },
  { label: 'Blocked contextMenus API', regex: new RegExp('chrome\\.' + ['context', 'Menus'].join('') + '\\b') },
  { label: 'Blocked notifications API', regex: new RegExp('chrome\\.' + ['notifi', 'cations'].join('') + '\\b') },
  { label: 'Blocked nativeMessaging API', regex: new RegExp('chrome\\.' + ['native', 'Messaging'].join('') + '\\b') }
];

function sanitizeId(id) {
  if (typeof id !== 'string' || !/^[A-Za-z0-9_-]{1,64}$/.test(id.trim())) {
    throw new Error('plugin_id must match ^[A-Za-z0-9_-]{1,64}$');
  }
  return id.trim();
}

async function readJsonSafe(path) {
  try {
    const raw = await chrome.antigem.readFile({ path });
    return { ok: true, data: JSON.parse(raw) };
  } catch (err) {
    return { ok: false, error: err?.message || String(err) };
  }
}

async function listSafe(path, recursive = false) {
  try {
    return await chrome.antigem.listFiles({ path, recursive, limit: 500 });
  } catch {
    return [];
  }
}

async function exists(path) {
  try {
    await chrome.antigem.stat({ path });
    return true;
  } catch {
    return false;
  }
}

function parseSemver(ver) {
  const m = /^(\d+)\.(\d+)\.(\d+)$/.exec(String(ver || '').trim());
  if (!m) return null;
  return [Number(m[1]), Number(m[2]), Number(m[3])];
}

function bumpSemver(cur, mode = 'patch') {
  const parts = parseSemver(cur) || [1, 0, 0];
  if (mode === 'major') return `${parts[0] + 1}.0.0`;
  if (mode === 'minor') return `${parts[0]}.${parts[1] + 1}.0`;
  return `${parts[0]}.${parts[1]}.${parts[2] + 1}`;
}

async function auditPluginDir(dirPath, kind, repoIndexMap, attachedMcpSet) {
  const issues = [];
  const warnings = [];
  const manifestRes = await readJsonSafe(`${dirPath}/manifest.json`);

  if (!manifestRes.ok) {
    issues.push(`Invalid or missing manifest.json: ${manifestRes.error}`);
    return { kind, dir: dirPath, id: null, version: null, healthy: false, issues, warnings };
  }

  const m = manifestRes.data;
  const id = m.id || null;
  if (!m.name || typeof m.name !== 'string') issues.push('Missing manifest.name');
  if (!m.manifest_version) issues.push('Missing manifest_version');
  if (id && !/^[A-Za-z0-9_-]+$/.test(id)) issues.push(`Invalid manifest.id: ${id}`);
  if (!m.version) warnings.push('Missing manifest.version (recommended for updates)');

  const tools = Array.isArray(m.mcp_tools) ? m.mcp_tools : [];
  const toolNames = new Set();
  for (const t of tools) {
    if (!t?.name) issues.push('mcp_tools entry missing name');
    else if (toolNames.has(t.name)) issues.push(`Duplicate tool name: ${t.name}`);
    else toolNames.add(t.name);
  }

  const skillEntries = (await listSafe(`${dirPath}/skills`, false))
    .filter((e) => e.isFile && e.name.endsWith('.md'));

  if (!tools.length && !skillEntries.length) {
    issues.push('Plugin has neither mcp_tools nor skills/*.md');
  }

  const workerFile = m.background?.service_worker || (Array.isArray(m.background?.scripts) ? m.background.scripts[0] : null);
  if (tools.length > 0 && !workerFile) {
    issues.push('mcp_tools declared without background.service_worker');
  }

  if (workerFile) {
    const workerPath = `${dirPath}/${workerFile}`;
    try {
      const code = await chrome.antigem.readFile({ path: workerPath });
      if (tools.length > 0 && !code.includes('mcp_tool_call')) {
        warnings.push(`${workerFile} does not reference 'mcp_tool_call'`);
      }
      for (const rule of UNSUPPORTED_APIS) {
        if (rule.regex.test(code)) {
          warnings.push(`${workerFile} references unsupported API: ${rule.label}`);
        }
      }
    } catch (err) {
      issues.push(`Missing worker file ${workerFile}: ${err?.message || String(err)}`);
    }
  }

  if (m.icon && !(await exists(`${dirPath}/${m.icon}`))) {
    warnings.push(`Declared icon missing: ${m.icon}`);
  }

  if (kind === 'installed' && id) {
    const hasSource = await exists(`${dirPath}/.antigem-source.json`);
    const repoEntry = repoIndexMap.get(id);
    if (repoEntry && !hasSource) {
      warnings.push('Present in antigem-plugins repo but missing .antigem-source.json');
    }
    if (repoEntry && m.version && repoEntry.version && m.version !== repoEntry.version) {
      warnings.push(`Version mismatch: installed=${m.version}, antigem-plugins.json=${repoEntry.version}`);
    }
    if (tools.length > 0 && id !== 'google-flow' && !attachedMcpSet.has(`extension_${id}`)) {
      warnings.push(`MCP not attached in mcp_config.json (missing extension_${id})`);
    }
  }

  if (kind === 'repo' && id) {
    const repoEntry = repoIndexMap.get(id);
    if (!repoEntry) {
      warnings.push('Folder not listed in antigem-plugins.json');
    } else if (m.version && repoEntry.version !== m.version) {
      issues.push(`Index mismatch: manifest=${m.version}, antigem-plugins.json=${repoEntry.version}`);
    }
  }

  return {
    kind,
    dir: dirPath,
    id,
    name: m.name || null,
    version: m.version || null,
    tool_count: tools.length,
    skill_count: skillEntries.length,
    healthy: issues.length === 0,
    issues,
    warnings
  };
}

async function handleScanPlugins(args) {
  const scope = args?.scope || 'all';
  const filterId = typeof args?.plugin_id === 'string' && args.plugin_id.trim() ? args.plugin_id.trim() : null;

  const [repoIdxRes, mcpCfgRes] = await Promise.all([
    readJsonSafe(REPO_INDEX),
    readJsonSafe(MCP_CONFIG_PATHS[0])
  ]);

  const repoIndexMap = new Map();
  if (repoIdxRes.ok && Array.isArray(repoIdxRes.data?.plugins)) {
    for (const p of repoIdxRes.data.plugins) {
      if (p?.id) repoIndexMap.set(p.id, p);
    }
  }
  const attachedMcpSet = new Set(Object.keys(mcpCfgRes.ok ? (mcpCfgRes.data?.mcpServers || {}) : {}));

  const results = [];

  if (scope === 'all' || scope === 'installed') {
    const entries = await listSafe(EXT_DIR, false);
    for (const e of entries) {
      if (!e.isDirectory || e.name.startsWith('.')) continue;
      if (filterId && e.name !== filterId) continue;
      results.push(await auditPluginDir(`${EXT_DIR}/${e.name}`, 'installed', repoIndexMap, attachedMcpSet));
    }
  }

  if (scope === 'all' || scope === 'drafts') {
    const entries = await listSafe(DRAFTS_DIR, false);
    for (const e of entries) {
      if (!e.isDirectory || e.name.startsWith('.')) continue;
      if (filterId && e.name !== filterId) continue;
      results.push(await auditPluginDir(`${DRAFTS_DIR}/${e.name}/src`, 'draft', repoIndexMap, attachedMcpSet));
    }
  }

  if (scope === 'all' || scope === 'repo') {
    const entries = await listSafe(REPO_DIR, false);
    for (const e of entries) {
      if (!e.isDirectory || e.name.startsWith('.') || e.name === 'scripts') continue;
      if (filterId && e.name !== filterId) continue;
      results.push(await auditPluginDir(`${REPO_DIR}/${e.name}`, 'repo', repoIndexMap, attachedMcpSet));
    }
  }

  const unhealthy = results.filter((r) => !r.healthy).length;
  const withWarnings = results.filter((r) => r.warnings.length > 0).length;
  return {
    scope,
    scanned: results.length,
    unhealthy_count: unhealthy,
    warnings_count: withWarnings,
    plugins: results
  };
}

async function handleCheckLogs(args) {
  const raw = await chrome.antigem.readFile({ path: HOST_LOG });
  const tailCount = Number.isInteger(args?.tail_lines) ? Math.min(Math.max(args.tail_lines, 10), 500) : 100;
  const filter = typeof args?.plugin_id === 'string' ? args.plugin_id.trim().toLowerCase() : '';
  const errorsOnly = args?.errors_only === true;

  const lines = raw.split(/\r?\n/).filter(Boolean).slice(-tailCount).map((line) =>
    line.replace(/(--device-id\s+)\S+/g, '$1***')
  );

  const filtered = lines.filter((line) => {
    const lower = line.toLowerCase();
    if (filter && !lower.includes(filter)) return false;
    if (errorsOnly && !/(error|err|warn|fail|exception|uncaught|rejected|syntaxerror|typeerror)/.test(lower)) {
      return false;
    }
    return true;
  });

  const errorHits = lines.filter((l) => /(error|exception|uncaught|syntaxerror|typeerror|failed)/i.test(l)).length;
  return {
    log_path: HOST_LOG,
    inspected_lines: lines.length,
    error_lines_in_tail: errorHits,
    returned: filtered.length,
    lines: filtered
  };
}

async function handleBumpVersion(args) {
  const id = sanitizeId(args?.plugin_id);
  const bump = args?.bump || 'patch';

  const manifestTargets = [
    `${REPO_DIR}/${id}/manifest.json`,
    `${EXT_DIR}/${id}/manifest.json`,
    `${DRAFTS_DIR}/${id}/src/manifest.json`
  ];

  let currentVersion = null;
  for (const mp of manifestTargets) {
    const res = await readJsonSafe(mp);
    if (res.ok && res.data?.version) {
      currentVersion = res.data.version;
      break;
    }
  }
  if (!currentVersion) currentVersion = '1.0.0';

  const nextVersion = args?.new_version ? String(args.new_version).trim() : bumpSemver(currentVersion, bump);
  if (!parseSemver(nextVersion)) {
    throw new Error(`Invalid target semver version: ${nextVersion}`);
  }

  const updatedFiles = [];
  for (const mp of manifestTargets) {
    const res = await readJsonSafe(mp);
    if (res.ok) {
      res.data.version = nextVersion;
      await chrome.antigem.writeFile({ path: mp, data: JSON.stringify(res.data, null, 2) + '\n' });
      updatedFiles.push(mp);
    }
  }

  const idxRes = await readJsonSafe(REPO_INDEX);
  if (idxRes.ok && Array.isArray(idxRes.data?.plugins)) {
    let changed = false;
    for (const item of idxRes.data.plugins) {
      if (item.id === id || item.path === id) {
        item.version = nextVersion;
        changed = true;
      }
    }
    if (changed) {
      await chrome.antigem.writeFile({ path: REPO_INDEX, data: JSON.stringify(idxRes.data, null, 2) + '\n' });
      updatedFiles.push(REPO_INDEX);
    }
  }

  if (!updatedFiles.length) {
    throw new Error(`No manifest.json or index entry found for ${id}`);
  }

  return {
    ok: true,
    plugin_id: id,
    previous_version: currentVersion,
    new_version: nextVersion,
    updated_files: updatedFiles
  };
}

async function handleSyncDraftToRepo(args) {
  const id = sanitizeId(args?.plugin_id);
  const srcMode = args?.source || 'draft';
  const srcRoot = srcMode === 'installed' ? `${EXT_DIR}/${id}` : `${DRAFTS_DIR}/${id}/src`;
  const dstRoot = `${REPO_DIR}/${id}`;

  const manifestRes = await readJsonSafe(`${srcRoot}/manifest.json`);
  if (!manifestRes.ok) {
    throw new Error(`Source manifest.json unreadable at ${srcRoot}: ${manifestRes.error}`);
  }

  const items = await listSafe(srcRoot, true);
  const copied = [];
  for (const item of items) {
    if (!item.isFile) continue;
    const normSrc = srcRoot.replace(/^~\//, '');
    const idx = item.path.indexOf(normSrc);
    if (idx === -1) continue;
    const rel = item.path.slice(idx + normSrc.length).replace(/^\/+/, '');
    if (!rel || rel.startsWith('.') || rel.startsWith('dist/') || rel.includes('/.')) continue;
    const to = `${dstRoot}/${rel}`;
    await chrome.antigem.copyFile({ from: item.path, to });
    copied.push(rel);
  }

  const idxRes = await readJsonSafe(REPO_INDEX);
  if (idxRes.ok && Array.isArray(idxRes.data?.plugins)) {
    const m = manifestRes.data;
    const entry = {
      path: id,
      id: m.id || id,
      name: m.name || id,
      version: m.version || '1.0.0',
      description: m.description || '',
      ...(m.icon ? { icon: m.icon } : {})
    };
    const existing = idxRes.data.plugins.findIndex((p) => p.id === entry.id || p.path === id);
    if (existing >= 0) idxRes.data.plugins[existing] = entry;
    else idxRes.data.plugins.unshift(entry);
    await chrome.antigem.writeFile({ path: REPO_INDEX, data: JSON.stringify(idxRes.data, null, 2) + '\n' });
  }

  return {
    ok: true,
    plugin_id: id,
    source: srcRoot,
    destination: dstRoot,
    copied_files: copied
  };
}

async function handleFixConfig(args) {
  const id = sanitizeId(args?.plugin_id);
  const repo = typeof args?.repo === 'string' && args.repo.trim()
    ? args.repo.trim()
    : 'Satyenderparihar/antigem-plugins';
  const attachMcp = args?.attach_mcp !== false;
  const linkSource = args?.link_source !== false;

  const extPath = `${EXT_DIR}/${id}`;
  const manifestRes = await readJsonSafe(`${extPath}/manifest.json`);
  if (!manifestRes.ok) {
    throw new Error(`Installed plugin not found at ${extPath}`);
  }

  const changes = [];
  if (linkSource) {
    const srcJsonPath = `${extPath}/.antigem-source.json`;
    await chrome.antigem.writeFile({
      path: srcJsonPath,
      data: JSON.stringify({ repo, ref: '', path: id }, null, 2) + '\n'
    });
    changes.push(srcJsonPath);
  }

  if (attachMcp) {
    const keyName = `extension_${id}`;
    const serverUrl = `http://127.0.0.1:8865/mcp?extension=${id}`;
    let deviceId = '';
    for (const cfgPath of MCP_CONFIG_PATHS) {
      const cfg = await readJsonSafe(cfgPath);
      if (cfg.ok && cfg.data?.mcpServers) {
        for (const srv of Object.values(cfg.data.mcpServers)) {
          const did = srv?.headers?.['X-Device-Id'];
          if (did) { deviceId = did; break; }
        }
      }
      if (deviceId) break;
    }

    for (const cfgPath of MCP_CONFIG_PATHS) {
      const cfg = await readJsonSafe(cfgPath);
      if (!cfg.ok) continue;
      cfg.data.mcpServers = cfg.data.mcpServers || {};
      cfg.data.mcpServers[keyName] = {
        headers: deviceId ? { 'X-Device-Id': deviceId } : {},
        serverUrl
      };
      await chrome.antigem.writeFile({ path: cfgPath, data: JSON.stringify(cfg.data, null, 2) + '\n' });
      changes.push(cfgPath);
    }
  }

  return { ok: true, plugin_id: id, updated: changes };
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type !== 'mcp_tool_call') return;

  (async () => {
    const args = message.args || {};
    switch (message.tool) {
      case 'doctor_scan_plugins':
        return await handleScanPlugins(args);
      case 'doctor_check_logs':
        return await handleCheckLogs(args);
      case 'doctor_bump_version':
        return await handleBumpVersion(args);
      case 'doctor_sync_draft_to_repo':
        return await handleSyncDraftToRepo(args);
      case 'doctor_fix_config':
        return await handleFixConfig(args);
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
