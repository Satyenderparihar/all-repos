#!/usr/bin/env node
// Blocky Shorts renderer driver — zero npm dependencies (talks to headless Chrome over CDP, or real Android Chrome via `browser`).
//
//   node render.mjs check   <project>                      validate story, write build/info.json + build/events.json
//   node render.mjs preview <project> [--every 0.5|--times 1,2.5] [--scale 0.5] [--cols 6] [--out name.jpg] [--frames]
//                                                           -> build/preview/sheet.jpg (+ single frames with --frames)
//   node render.mjs browser <project> [--host 127.0.0.1] [--port N] [--res 720|1080] [--mobile] [--fast] [--raw] [--clean]
//                                                           -> open printed URL in Android Chrome (uses real phone GPU + WebCodecs!)
//   node render.mjs fast    <project> [--mobile] [--fast] [--res 720|1080] [--workers N] [--upscale 720|1080|0] [--hw] [--raw] [--lowram] [--clean]
//                                                           -> single-pass direct pipe (WebCodecs GPU H.264 or binary RGBA) to out/<title>.mp4
//   node render.mjs frames  <project> [--fps 30] [--from N] [--to M] [--budget 280] [--workers 1] [--cpu] [--mobile] [--lowram]
//                                                           -> build/frames/00000.jpg ... (resumable; skips existing)
//   node render.mjs shots   <project> [--only 3,5] [--workers 3] [--preview] [--mobile] [--fast] [--res 720|1080] [--force] [--lowram]
//                                                           -> build/shots/shot_01.mp4 ... one file per shot; unchanged shots are skipped
//   node render.mjs join    <project> [--preview] [--upscale 1080] [--crf 18] [--reencode] [--lowram] [--clean]
//                                                           -> joins the shot files + build/mix.wav -> out/<title>.mp4 (stream-copy when possible)
//   node render.mjs clean   <project>                       remove temp caches (build/shots, frames, preview, mix_raw.wav) to free storage
//   node render.mjs still   <project> --t 3.2 [--res 720|1080] [--out file.png]   one full-quality PNG frame
//   node render.mjs profile <project> [--from 0] [--to 150] [any quality flag]    ms per frame, per stage
//   node render.mjs eval    <project> --js "ENGINE.info()"                     evaluate JS in engine context
//   Options: --project <dir> (alternative to positional <project>), -h / --help
//
// Rendering uses the GPU when Chrome can reach one (auto-accelerating with WebCodecs H.264), else SwiftShader (CPU).
// Presets:
//   --mobile  = CPU-safe 540p -> crisp sharpened 720p @ 30fps (shadow=low 1024px, post=0, blur=0, dof=0, samples=0, lazy=1, full grade/walkers/sky, crf=18); on `browser` enables --lowram only (keeps full GPU quality)
//   --lowram  = auto on <=5.5 GB RAM / Termux / --mobile: single Chrome, 512MB V8 heap, no /dev/shm, x264 -threads 2 -rc-lookahead 10, WebCodecs maxQueue=2 (ZERO visual quality loss)
//   --fast    = samples=0, blursamples=6, lazy=1, x264=veryfast crf=18 (keeps 720p/1080p, shadows, bloom, DoF, grade, walkers, 30fps)
//   --preview = 540x960, JPEG, low shadows, no bloom/MSAA, no motion blur (for motion tests)
// Env: CHROME_PATH to force a browser binary.
import { spawn, execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';

const SKILL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const VALID_CMDS = new Set(['clean', 'check', 'preview', 'browser', 'fast', 'frames', 'shots', 'join', 'still', 'profile', 'eval']);
const BOOL_FLAGS = new Set([
  'help', 'mobile', 'fast', 'preview', 'raw', 'lowram', 'clean', 'hw', 'cpu',
  'no-cache', 'no-audio', 'frames', 'force', 'reencode', 'lossless',
]);
const rawArgs = process.argv.slice(2);
const pos = [], opt = {};
let afterDash = false;
for (let i = 0; i < rawArgs.length; i++) {
  const a = rawArgs[i];
  if (afterDash) { pos.push(a); continue; }
  if (a === '--') { afterDash = true; continue; }
  if (a === '-h' || a === '--help') { opt.help = true; continue; }
  if (a.startsWith('--')) {
    const eq = a.indexOf('=');
    if (eq !== -1) {
      opt[a.slice(2, eq)] = a.slice(eq + 1);
    } else {
      const k = a.slice(2);
      if (BOOL_FLAGS.has(k)) {
        opt[k] = true;
      } else {
        const nxt = rawArgs[i + 1];
        opt[k] = (nxt !== undefined && !nxt.startsWith('-')) ? rawArgs[++i] : true;
      }
    }
  } else {
    pos.push(a);
  }
}

const printUsage = () => {
  console.log(fs.readFileSync(new URL(import.meta.url), 'utf8').split('\n').slice(1, 29).join('\n'));
};

const cmd = pos[0];
if (opt.help || cmd === 'help') {
  printUsage();
  process.exit(0);
}
if (!cmd) {
  printUsage();
  process.exit(1);
}
if (!VALID_CMDS.has(cmd)) {
  console.error('unknown command ' + cmd);
  process.exit(1);
}
if (opt.project === true) {
  console.error('--project requires a directory path');
  process.exit(1);
}
const projArg = (typeof opt.project === 'string' && opt.project.length) ? opt.project : pos[1];
if (!projArg || projArg.startsWith('-')) {
  printUsage();
  process.exit(1);
}
if (cmd === 'eval' && (opt.js == null || opt.js === true)) {
  console.error('eval requires --js "<expression>"');
  process.exit(1);
}
const PROJ = path.resolve(projArg);
const BUILD = path.join(PROJ, 'build');
if (!fs.existsSync(path.join(PROJ, 'story.json'))) { console.error('No story.json in ' + PROJ); process.exit(1); }
if (cmd !== 'clean') fs.mkdirSync(BUILD, { recursive: true });

const isMobile = !!opt.mobile;
const isFast = !!opt.fast;
const isLowRam = !!opt.lowram || isMobile || os.totalmem() <= 5.5 * 1024 ** 3 || !!process.env.TERMUX_VERSION;

// ---------------------------------------------------------------- find chrome
export function findChrome() {
  const c = [process.env.CHROME_PATH];
  for (const n of ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'chrome-headless-shell', 'headless_shell']) { try { c.push(execSync(`command -v ${n}`, { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim()); } catch { } }
  c.push(
    '/data/data/com.termux/files/usr/bin/chromium',
    '/data/data/com.termux/files/usr/bin/chromium-browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  );
  const home = os.homedir();
  for (const base of [path.join(home, '.cache/ms-playwright'), path.join(home, '.cache/puppeteer'), path.join(home, 'Library/Caches/ms-playwright'), '/ms-playwright', '/opt/pw-browsers']) {
    try { for (const f of walk(base, 4)) if (/(chrome|headless_shell|chrome-headless-shell|Chromium)$/.test(f) && fs.statSync(f).isFile()) c.push(f); } catch { }
  }
  return c.find(p => p && fs.existsSync(p));
}
function* walk(dir, depth) { if (depth < 0) return; for (const e of fs.readdirSync(dir, { withFileTypes: true })) { const p = path.join(dir, e.name); if (e.isDirectory()) yield* walk(p, depth - 1); else yield p; } }

// ---------------------------------------------------------------- static server + binary frame pipe + browser session hooks
const TYPES = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.otf': 'font/otf', '.ttf': 'font/ttf', '.woff': 'font/woff', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
const pipes = new Map();
let browserSession = null;

function readReqBody(q) {
  return new Promise((res, rej) => {
    const chunks = [];
    q.on('data', c => chunks.push(c));
    q.on('end', () => res(chunks.length === 1 ? chunks[0] : Buffer.concat(chunks)));
    q.on('error', rej);
  });
}

function serve(host = '127.0.0.1', listenPort = 0) {
  return new Promise(res => {
    const srv = http.createServer(async (q, r) => {
      let u;
      try { u = decodeURIComponent((q.url || '/').split('?')[0]); }
      catch { r.writeHead(400); r.end('bad url'); return; }
      if (q.method === 'POST' && u.startsWith('/pipe/')) {
        const id = u.slice(6);
        const st = pipes.get(id);
        if (!st) { r.writeHead(404); r.end('unknown pipe'); return; }
        try {
          const buf = await readReqBody(q);
          if (st.failed) { r.writeHead(500); r.end(st.failed); return; }
          const ok = st.stdin.write(buf);
          st.onFrame?.();
          const done = () => { if (!r.writableEnded) { r.writeHead(st.failed ? 500 : 200); r.end(st.failed || 'ok'); } };
          if (ok) done();
          else {
            const onDrain = () => { st.unblock.delete(onDrain); done(); };
            st.unblock.add(onDrain);
            st.stdin.once('drain', onDrain);
          }
        } catch (err) { if (!r.writableEnded) { r.writeHead(500); r.end(String(err)); } }
        return;
      }
      if (q.method === 'POST' && u === '/browser-begin' && browserSession) {
        try {
          const body = JSON.parse((await readReqBody(q)).toString('utf8'));
          const resp = await browserSession.onBegin(body);
          r.writeHead(200, { 'Content-Type': 'application/json' });
          r.end(JSON.stringify(resp));
        } catch (e) { r.writeHead(500); r.end(String(e.message || e)); }
        return;
      }
      if (q.method === 'POST' && u === '/browser-finish' && browserSession) {
        try {
          const resp = await browserSession.onFinish();
          r.writeHead(200, { 'Content-Type': 'application/json' });
          r.end(JSON.stringify(resp));
        } catch (e) { r.writeHead(500); r.end(String(e.message || e)); }
        return;
      }
      const file = u.startsWith('/project/') ? path.join(PROJ, u.slice(9)) : path.join(SKILL, u);
      fs.readFile(file, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream', 'Cache-Control': 'no-store' }); r.end(d); });
    }).listen(listenPort, host, () => res(srv));
  });
}

let pipeSeq = 0;
function openPipeStream(port, ffmpegArgs, onFrame) {
  const id = String(++pipeSeq);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', ...ffmpegArgs], { stdio: ['pipe', 'inherit', 'pipe'] });
  let errBuf = '';
  ff.stderr.on('data', d => { errBuf += d; process.stderr.write(d); });
  const st = { stdin: ff.stdin, onFrame, failed: null, unblock: new Set() };
  const flushUnblock = () => { for (const fn of [...st.unblock]) fn(); };
  const done = new Promise((res, rej) => {
    ff.on('error', e => {
      pipes.delete(id);
      if (!st.failed) st.failed = e.message || String(e);
      flushUnblock();
      rej(new Error(st.failed));
    });
    ff.stdin.on('error', e => { if (!st.failed) st.failed = e.message || String(e); flushUnblock(); });
    ff.on('exit', c => {
      pipes.delete(id);
      if (c) { st.failed = `ffmpeg failed (${c}): ${errBuf}`; flushUnblock(); rej(new Error(st.failed)); }
      else { flushUnblock(); res(); }
    });
  });
  pipes.set(id, st);
  const finish = () => { if (!ff.stdin.writableEnded && !ff.stdin.destroyed) ff.stdin.end(); return done; };
  const abort = () => { try { ff.kill('SIGKILL'); } catch { } };
  return { id, path: `/pipe/${id}`, url: `http://127.0.0.1:${port}/pipe/${id}`, finish, abort, done };
}

// ---------------------------------------------------------------- minimal CDP client
async function getWS() { if (globalThis.WebSocket) return globalThis.WebSocket; try { return (await import('ws')).default; } catch { console.error('Need Node 22+ (built-in WebSocket) or `npm i ws`.'); process.exit(1); } }
async function launch(chrome, gpu) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'bs-chrome-'));
  const args = ['--headless=new', '--no-sandbox', '--remote-debugging-port=0', `--user-data-dir=${dir}`, '--no-first-run', '--mute-audio', '--hide-scrollbars', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-background-networking', '--disable-component-update', '--no-default-browser-check', '--disable-sync', '--ignore-gpu-blocklist'];
  if (isLowRam) args.push('--disable-dev-shm-usage', '--renderer-process-limit=1', '--js-flags=--max-old-space-size=512', '--disable-gpu-shader-disk-cache');
  args.push('about:blank');
  if (!gpu) args.unshift('--use-angle=swiftshader', '--enable-unsafe-swiftshader');
  else args.unshift(...(process.platform === 'win32' ? ['--use-angle=d3d11', '--use-gl=angle'] : []), '--enable-gpu', '--disable-software-rasterizer');
  const p = spawn(chrome, args, { stdio: ['ignore', 'ignore', 'pipe'] });
  const wsUrl = await new Promise((res, rej) => {
    let buf = '';
    const to = setTimeout(() => rej(new Error('Chrome did not start:\n' + buf)), 30000);
    p.on('error', e => { clearTimeout(to); rej(e); });
    p.stderr.on('data', d => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) { clearTimeout(to); res(m[1]); } });
    p.on('exit', c => { clearTimeout(to); rej(new Error('Chrome exited ' + c + '\n' + buf)); });
  });
  const WS = await getWS(); const ws = new WS(wsUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let id = 0; const pend = new Map();
  ws.onmessage = (m) => { const msg = JSON.parse(typeof m.data === 'string' ? m.data : m.data.toString()); if (msg.id && pend.has(msg.id)) { const { res, rej } = pend.get(msg.id); pend.delete(msg.id); msg.error ? rej(new Error(msg.error.message)) : res(msg.result); } };
  const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const i = ++id; pend.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
  const evaluate = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }, sessionId); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
  const close = () => { try { ws.close(); } catch { } p.kill('SIGKILL'); try { fs.rmSync(dir, { recursive: true, force: true }); } catch { } };
  return { send, sessionId, evaluate, close };
}
// GPU by default (about 15-30x faster, same shaders); falls back to SwiftShader if Chrome only gets a software device. --cpu forces software.
let GPU = null;
async function gpuOK(chrome) {
  if (GPU !== null) return GPU; if (opt.cpu) return (GPU = false);
  const cacheP = path.join(os.tmpdir(), 'bs_gpu_probe.json');
  let mtime = 0; try { mtime = fs.statSync(chrome).mtimeMs; } catch { }
  if (!opt['no-cache']) {
    try {
      const c = JSON.parse(fs.readFileSync(cacheP, 'utf8'));
      if (c.chrome === chrome && c.mtime === mtime && Date.now() - c.ts < 86400000) {
        GPU = !!c.gpu;
        console.log(GPU ? `renderer: GPU (${c.name}, cached)` : `renderer: software (cached: ${c.name || 'none'})`);
        return GPU;
      }
    } catch { }
  }
  let name = '';
  try { const b = await launch(chrome, true); name = await b.evaluate("(()=>{const c=document.createElement('canvas').getContext('webgl2');if(!c)return '';const e=c.getExtension('WEBGL_debug_renderer_info');return e?c.getParameter(e.UNMASKED_RENDERER_WEBGL):'webgl2'})()"); b.close();
    GPU = !!name && !/swiftshader|llvmpipe|software/i.test(name); console.log(GPU ? `renderer: GPU (${name})` : `renderer: software (no usable GPU: ${name || 'none'})`);
  } catch (e) { GPU = false; console.log('renderer: software (GPU launch failed)'); }
  try { fs.writeFileSync(cacheP, JSON.stringify({ chrome, mtime, gpu: GPU, name, ts: Date.now() })); } catch { }
  return GPU;
}
async function openEngine(chrome, port, q = '') {
  const b = await launch(chrome, await gpuOK(chrome));
  await b.send('Page.navigate', { url: `http://127.0.0.1:${port}/engine/index.html?project=/project/${q}` }, b.sessionId);
  const t0 = Date.now();
  while (true) {
    const st = await b.evaluate('JSON.stringify({ready: !!window.READY, err: window.ENGINE_ERROR || null})').catch(() => '{}');
    const s = JSON.parse(st || '{}'); if (s.ready) break; if (s.err) { b.close(); throw new Error('Engine error: ' + s.err); }
    if (Date.now() - t0 > 180000) { b.close(); throw new Error('Engine did not become ready in 180 s'); }
    await new Promise(r => setTimeout(r, 250));
  }
  return b;
}
const save = (file, dataUrl) => fs.writeFileSync(file, Buffer.from(dataUrl.split(',')[1], 'base64'));

// ---------------------------------------------------------------- hardware / codec helpers
let _encList = null;
function hasEncoder(name) {
  if (_encList === null) {
    try { _encList = execSync('ffmpeg -hide_banner -encoders', { stdio: ['ignore', 'pipe', 'ignore'] }).toString(); }
    catch { _encList = ''; }
  }
  return _encList.includes(name);
}
function videoCodecArgs(forIntermediate = false) {
  if (opt.lossless && forIntermediate) return ['-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv444p'];
  if (opt.hw) {
    if (hasEncoder('h264_videotoolbox')) return ['-c:v', 'h264_videotoolbox', '-b:v', String(opt.bv || '6M'), '-pix_fmt', 'yuv420p'];
    if (hasEncoder('h264_mediacodec')) return ['-c:v', 'h264_mediacodec', '-b:v', String(opt.bv || '5M'), '-pix_fmt', 'yuv420p'];
  }
  const preset = String(opt.x264 || ((isMobile && GPU === false) ? 'ultrafast' : 'veryfast'));
  const crf = String(opt.crf || 18);
  const args = ['-c:v', 'libx264', '-preset', preset, '-crf', crf, '-pix_fmt', 'yuv420p'];
  if (isLowRam) args.push('-threads', '2', '-rc-lookahead', '10');
  return args;
}
function upscaleFilter(info, up) {
  if (!up || up <= 0 || !info?.width || !info?.height) return null;
  const shortEdge = Math.max(1, Math.min(info.width, info.height));
  let w = Math.round(up * (info.width / shortEdge));
  let h = Math.round(w * info.height / info.width);
  if (w % 2) w++; if (h % 2) h++;
  if (w <= info.renderWidth && h <= info.renderHeight) return null;
  return `scale=${w}:${h}:flags=lanczos,cas=0.35`;
}
function resolveUpscale(info = null) {
  if (opt.upscale != null && opt.upscale !== true) return Number(opt.upscale) || 0;
  if (isMobile && !opt.res) {
    const shortEdge = info ? Math.min(info.width || 720, info.height || 1280) : 720;
    return shortEdge >= 1080 ? 1080 : 720;
  }
  return 0;
}
function dirBytes(p) {
  if (!fs.existsSync(p)) return 0;
  const st = fs.statSync(p);
  if (!st.isDirectory()) return st.size;
  let sum = 0; for (const e of fs.readdirSync(p, { withFileTypes: true })) sum += dirBytes(path.join(p, e.name));
  return sum;
}
function cleanProjectBuild() {
  let freed = 0, removed = 0;
  for (const name of ['shots', 'shots_preview', 'frames', 'preview', 'fast_chunks', 'mix_raw.wav']) {
    const target = path.join(BUILD, name);
    if (fs.existsSync(target)) { freed += dirBytes(target); fs.rmSync(target, { recursive: true, force: true }); removed++; }
  }
  console.log(`clean: removed ${removed} cache item(s), freed ${(freed / 1048576).toFixed(1)} MB`);
}
function outputPathOf(info, up) {
  const story = JSON.parse(fs.readFileSync(path.join(PROJ, 'story.json'), 'utf8'));
  const title = (story.title || 'short').replace(/[^\w-]+/g, '_').replace(/^_|_$/g, '').toLowerCase() || 'short';
  const suffix = opt.preview ? '_preview' : up ? `_${up}p` : (isMobile ? '_mobile' : '');
  const out = (typeof opt.out === 'string' && opt.out.length) ? path.resolve(opt.out) : path.join(PROJ, 'out', `${title}${suffix}.mp4`);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  return { story, out };
}
function cachedInfo() {
  const infoP = path.join(BUILD, 'info.json');
  if (!fs.existsSync(infoP)) return null;
  const infoMt = fs.statSync(infoP).mtimeMs;
  if (fs.statSync(path.join(PROJ, 'story.json')).mtimeMs > infoMt) return null;
  const timP = path.join(BUILD, 'timing.json');
  const hasTim = fs.existsSync(timP);
  if (hasTim && fs.statSync(timP).mtimeMs > infoMt) return null;
  try {
    const info = JSON.parse(fs.readFileSync(infoP, 'utf8'));
    if ((info.timing && info.timing !== 'estimated') !== hasTim) return null;
    return info;
  } catch { return null; }
}
function buildStreamInputArgs(wcCodec, rw, rh, fps) {
  if (wcCodec) return ['-f', 'h264', '-r', String(fps), '-fflags', '+genpts', '-i', 'pipe:0'];
  return ['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${rw}x${rh}`, '-r', String(fps), '-i', 'pipe:0'];
}
const wcCopyArgs = (fps) => ['-c:v', 'copy', '-bsf:v', `setts=pts=N/(${fps}*TB):dts=N/(${fps}*TB)`];
const concatLine = (f) => `file '${String(f).replace(/\\/g, '/').replace(/'/g, "'\\''")}'`;

// ---------------------------------------------------------------- main
if (cmd === 'clean') {
  cleanProjectBuild();
  process.exit(0);
}
const needChrome = cmd !== 'browser' && cmd !== 'join';
const chrome = findChrome();
if (needChrome && !chrome) { console.error('No Chrome/Chromium found. Run scripts/setup.sh, or set CHROME_PATH (or use `render.mjs browser`).'); process.exit(2); }
const listenHost = opt.host ? String(opt.host) : '127.0.0.1';
const listenPort = opt.port ? Number(opt.port) : 0;
const srv = await serve(listenHost, listenPort); const port = srv.address().port;
const qs = (o) => Object.entries(o).filter(([, v]) => v != null).map(([k, v]) => `&${k}=${v}`).join('');
// quality: --mobile, --fast, --preview presets, or individual flags. Full quality when nothing is given.
const RES_SCALE = { 540: .75, 720: 1, 1080: 1.5 };
const quality = (extra = {}, allowMobileDownscale = true) => {
  const p = {};
  if (isMobile && allowMobileDownscale) Object.assign(p, { scale: .75, shadow: 'low', post: 0, blur: 0, dof: 0, samples: 0, lazy: 1 });
  else if (isMobile) Object.assign(p, { lazy: 1 });
  else if (isFast) Object.assign(p, { samples: 0, blursamples: 6, lazy: 1 });
  if (opt.preview) Object.assign(p, { scale: .75, shadow: 'low', post: 0, blur: 0, q: .85 });
  if (opt.res) p.scale = RES_SCALE[opt.res] ?? Number(opt.res) / 720;
  for (const k of ['scale', 'shadow', 'post', 'blur', 'grade', 'q', 'merge', 'dof', 'dofdbg', 'samples', 'blursamples', 'maxwalkers', 'light', 'lazy']) {
    if (opt[k] != null && opt[k] !== true) p[k] = opt[k];
  }
  return { ...p, ...extra };
};
const defaultFps = Number(opt.fps || 0) || undefined;
const ffmpeg = (args) => new Promise((res, rej) => {
  const p = spawn('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: ['ignore', 'inherit', 'inherit'] });
  p.on('error', rej);
  p.on('exit', c => c ? rej(new Error('ffmpeg failed (' + c + ')')) : res());
});
const hashOf = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(16); };
const engineVersion = () => fs.readdirSync(path.join(SKILL, 'engine/js')).map(f => f + fs.statSync(path.join(SKILL, 'engine/js', f)).mtimeMs).join();

try {
  if (cmd === 'check') {
    const b = await openEngine(chrome, port, qs({ scale: .25, post: 0, blur: 0, dof: 0, shadow: 'off', lazy: 1 }));
    try {
      const info = await b.evaluate('ENGINE.info()'); const ev = await b.evaluate('ENGINE.events()');
      fs.writeFileSync(path.join(BUILD, 'info.json'), JSON.stringify(info, null, 1)); fs.writeFileSync(path.join(BUILD, 'events.json'), JSON.stringify(ev, null, 1));
      console.log(`OK  duration ${info.duration.toFixed(2)}s  ${info.shots.length} shots  ${info.lines.length} lines  timing: ${info.timing}  sound events: ${ev.length}`);
      info.shots.forEach(s => console.log(`  shot ${s.i + 1}  ${s.start.toFixed(2)}–${s.end.toFixed(2)}s  [${s.set}]  ${s.lines.join(' / ')}`));
      if (info.warnings.length) { console.log('\nWARNINGS:'); info.warnings.forEach(w => console.log('  - ' + w)); } else console.log('\nNo warnings.');
    } finally { b.close(); }
  } else if (cmd === 'preview') {
    const scale = Number(opt.scale || .5); const fps = defaultFps || 30;
    const b = await openEngine(chrome, port, qs(quality({ scale: opt.preview ? .5 : scale, fps, q: .85, lazy: 1 })));
    try {
      const info = await b.evaluate('ENGINE.info()');
      let times = opt.times ? String(opt.times).split(',').map(Number).filter(Number.isFinite) : null;
      if (!times || !times.length) {
        const every = Number(opt.every || 0);
        times = every > 0
          ? []
          : info.shots.flatMap(s => [
              Math.min(Math.max(0, s.end - .001), s.start + .05),
              (s.start + s.end) / 2,
              Math.max(s.start, s.end - .08),
            ]);
        if (every > 0) for (let t = 0; t < info.duration; t += every) times.push(+t.toFixed(3));
      }
      const dir = path.join(BUILD, 'preview'); fs.mkdirSync(dir, { recursive: true });
      const cols = Math.max(1, Number(opt.cols || 6));
      const outSpec = (typeof opt.out === 'string' && opt.out.length) ? opt.out : 'sheet.jpg';
      const outPath = path.isAbsolute(outSpec) ? outSpec : path.join(dir, outSpec);
      fs.mkdirSync(path.dirname(outPath), { recursive: true });
      save(outPath, await b.evaluate(`ENGINE.sheet(${JSON.stringify(times)}, ${cols}, ${Number(opt.thumb || 240)})`));
      if (opt.frames) for (const t of times) save(path.join(dir, `t${t.toFixed(2).padStart(6, '0')}.jpg`), await b.evaluate(`ENGINE.frameAt(${t})`));
      console.log(`contact sheet (${times.length} frames): ${outPath}`);
      const w = info.warnings; if (w.length) { console.log('WARNINGS:'); w.forEach(x => console.log('  - ' + x)); }
    } finally { b.close(); }
  } else if (cmd === 'browser') {
    const QY = quality({ fps: defaultFps }, false);
    if (opt.raw) QY.raw = 1;
    if (isLowRam) QY.lowram = 1;
    const hostHint = listenHost === '0.0.0.0' ? '127.0.0.1' : listenHost;
    const url = `http://${hostHint}:${port}/engine/browser.html?project=/project/${qs(QY)}`;
    console.log('\n=== ANDROID / DESKTOP CHROME HARDWARE GPU RENDER ===');
    console.log(`Open this URL in Chrome on your phone/PC:\n  ${url}\n`);
    if (listenHost === '0.0.0.0') {
      const ips = Object.values(os.networkInterfaces()).flat().filter(x => x && x.family === 'IPv4' && !x.internal).map(x => x.address);
      for (const ip of ips) console.log(`  LAN URL: http://${ip}:${port}/engine/browser.html?project=/project/${qs(QY)}`);
    }
    console.log('Waiting for browser connection... (Ctrl+C to cancel)\n');
    let ps = null, outPath = null;
    await new Promise((resolveDone, rejectDone) => {
      browserSession = {
        onBegin: async ({ mode, codec, info }) => {
          if (ps) { ps.abort(); ps = null; }
          fs.writeFileSync(path.join(BUILD, 'info.json'), JSON.stringify(info, null, 1));
          fs.writeFileSync(path.join(BUILD, 'render.json'), JSON.stringify({ fps: info.fps, frames: info.frames, duration: info.duration, width: info.width, height: info.height }));
          const up = (opt.upscale != null && opt.upscale !== true) ? (Number(opt.upscale) || 0) : 0;
          const vf = upscaleFilter(info, up);
          const { out } = outputPathOf(info, up);
          outPath = out;
          const mix = path.join(BUILD, 'mix.wav'); const audio = fs.existsSync(mix) && !opt['no-audio'];
          const useWc = mode === 'webcodecs' && !vf;
          const args = useWc
            ? ['-f', 'h264', '-r', String(info.fps), '-fflags', '+genpts', '-i', 'pipe:0']
            : ['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${info.renderWidth}x${info.renderHeight}`, '-r', String(info.fps), '-i', 'pipe:0'];
          if (audio) args.push('-i', mix);
          if (useWc) args.push(...wcCopyArgs(info.fps));
          else { if (vf) args.push('-vf', vf); args.push(...videoCodecArgs(false)); }
          args.push('-movflags', '+faststart');
          if (audio) args.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
          args.push(out);
          let count = 0; const t0 = Date.now();
          ps = openPipeStream(port, args, () => {
            count++;
            if (count % 30 === 0 || count === info.frames) console.log(`  received ${count}/${info.frames} chunks (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
          });
          ps.done.catch(rejectDone);
          console.log(`Browser connected (${mode}${codec ? ' ' + codec : ''}) -> ${out}`);
          return { pipeUrl: ps.path };
        },
        onFinish: async () => {
          if (!ps) throw new Error('No active render stream');
          await ps.finish();
          console.log(`DONE -> ${outPath}`);
          if (opt.clean) cleanProjectBuild();
          resolveDone();
          return { out: outPath };
        },
      };
    });
  } else if (cmd === 'fast') {
    // Single-pass direct binary pipe: prefers WebCodecs hardware H.264 on GPU when available, else binary RGBA -> ffmpeg.
    const QY = quality({ fps: defaultFps });
    const workers = Math.max(1, Number(opt.workers || ((isMobile || isLowRam) ? 1 : 2)));
    const hasGpu = await gpuOK(chrome);
    if (!hasGpu && (isMobile || process.env.TERMUX_VERSION)) {
      const hintProj = /\s/.test(projArg) ? `"${projArg}"` : projArg;
      console.log(`tip: CPU SwiftShader active — for ~10-20x faster Hardware GPU @ 720p on Android, use Chrome: node scripts/render.mjs browser ${hintProj}`);
    }
    const willTryWc = hasGpu && !opt.raw && !opt.lossless && !isMobile && !opt.upscale && !opt.x264 && !opt.crf && !opt.hw;
    const fastQS = (useWc) => qs({ ...QY, readback: useWc ? undefined : 1 });
    const b0 = await openEngine(chrome, port, fastQS(willTryWc));
    let browsers = [b0];
    try {
      const info = await b0.evaluate('ENGINE.info()');
      const up = resolveUpscale(info);
      fs.writeFileSync(path.join(BUILD, 'info.json'), JSON.stringify(info, null, 1));
      fs.writeFileSync(path.join(BUILD, 'render.json'), JSON.stringify({ fps: info.fps, frames: info.frames, duration: info.duration, width: info.width, height: info.height }));
      const fps = info.fps; const rw = info.renderWidth, rh = info.renderHeight;
      const vf = upscaleFilter(info, up);
      const { out } = outputPathOf(info, up);
      const mix = path.join(BUILD, 'mix.wav'); const audio = fs.existsSync(mix) && !opt['no-audio'];
      const canTryWc = hasGpu && !opt.raw && !opt.lossless && !vf && !opt.x264 && !opt.crf && !opt.hw;
      const wcCodec = canTryWc ? await b0.evaluate('ENGINE.canWebCodecs()') : false;
      const vArgs = wcCodec ? wcCopyArgs(fps) : videoCodecArgs(false);
      const effWorkers = Math.min(workers, Math.max(1, Math.floor(info.frames / 30) || 1));
      console.log(`FAST ${info.frames} frames @ ${fps}fps (${rw}x${rh}${up ? ` -> ${up}p` : ''}, ${info.duration.toFixed(2)}s), ${effWorkers} worker(s), ${wcCodec ? `WebCodecs(${wcCodec})` : 'raw-pipe'}${isLowRam ? ', lowram' : ''}, ${JSON.stringify(QY)}`);
      const T0 = Date.now(); let done = 0;
      const tickProgress = () => {
        done++;
        if (done % 60 === 0 || done === info.frames) {
          const el = (Date.now() - T0) / 1000;
          const left = Math.max(0, el / done * (info.frames - done));
          console.log(`  ${done}/${info.frames} frames  ${el.toFixed(1)}s elapsed, ~${left.toFixed(1)}s left`);
        }
      };
      const streamCmd = (f0, f1, url) => wcCodec
        ? `ENGINE.streamH264(${f0}, ${f1}, ${JSON.stringify(url)}, {codec:${JSON.stringify(wcCodec)},maxQueue:${isLowRam ? 2 : 4}})`
        : `ENGINE.streamFrames(${f0}, ${f1}, ${JSON.stringify(url)})`;
      if (effWorkers === 1) {
        const args = buildStreamInputArgs(wcCodec, rw, rh, fps);
        if (audio) args.push('-i', mix);
        if (vf && !wcCodec) args.push('-vf', vf);
        args.push(...vArgs, '-movflags', '+faststart');
        if (audio) args.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
        args.push(out);
        const ps = openPipeStream(port, args, tickProgress);
        try {
          await b0.evaluate(streamCmd(0, info.frames, ps.url));
        } catch (err) {
          ps.abort();
          throw err;
        } finally {
          b0.close();
        }
        await ps.finish();
      } else {
        const fdir = path.join(BUILD, 'fast_chunks'); fs.rmSync(fdir, { recursive: true, force: true }); fs.mkdirSync(fdir, { recursive: true });
        const per = Math.ceil(info.frames / effWorkers);
        const ranges = [];
        for (let w = 0; w < effWorkers; w++) {
          const f0 = w * per, f1 = Math.min(info.frames, (w + 1) * per);
          if (f0 < f1) ranges.push({ w, f0, f1, file: path.join(fdir, `chunk_${String(w).padStart(2, '0')}.mp4`) });
        }
        browsers = [b0, ...(await Promise.all(ranges.slice(1).map(() => openEngine(chrome, port, fastQS(!!wcCodec)))))];
        await Promise.all(ranges.map(async (rg, idx) => {
          const b = browsers[idx];
          const args = buildStreamInputArgs(wcCodec, rw, rh, fps);
          if (vf && !wcCodec) args.push('-vf', vf);
          args.push(...vArgs);
          if (!wcCodec) args.push('-video_track_timescale', '90000', '-g', String(Math.round(fps)));
          args.push(rg.file);
          const ps = openPipeStream(port, args, tickProgress);
          try {
            await b.evaluate(streamCmd(rg.f0, rg.f1, ps.url));
          } catch (err) {
            ps.abort();
            throw err;
          } finally {
            b.close();
          }
          await ps.finish();
        }));
        const list = path.join(fdir, 'concat.txt');
        fs.writeFileSync(list, ranges.map(r => concatLine(r.file)).join('\n'));
        const jArgs = ['-f', 'concat', '-safe', '0', '-i', list];
        if (audio) jArgs.push('-i', mix);
        jArgs.push('-c:v', 'copy', '-movflags', '+faststart');
        if (audio) jArgs.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
        jArgs.push(out);
        await ffmpeg(jArgs);
        fs.rmSync(fdir, { recursive: true, force: true });
      }
      console.log(`video: ${out}  (${((Date.now() - T0) / 1000).toFixed(1)}s total, audio: ${audio ? 'yes' : 'no'})`);
      if (opt.clean) cleanProjectBuild();
    } finally {
      for (const b of browsers) try { b.close(); } catch { }
    }
  } else if (cmd === 'frames') {
    const fps = defaultFps; const workers = Math.max(1, Number(opt.workers || 1)); const budget = Number(opt.budget || 0) * 1000;
    const dir = path.join(BUILD, 'frames'); fs.mkdirSync(dir, { recursive: true });
    const QY = quality({ fps });
    const b0 = await openEngine(chrome, port, qs(QY));
    let browsers = [b0];
    try {
      const info = await b0.evaluate('ENGINE.info()');
      fs.writeFileSync(path.join(BUILD, 'render.json'), JSON.stringify({ fps: info.fps, frames: info.frames, duration: info.duration, width: info.width, height: info.height }));
      const from = Number(opt.from || 0), to = Math.min(Number(opt.to ?? info.frames), info.frames);
      const todo = []; for (let i = from; i < to; i++) if (!fs.existsSync(path.join(dir, String(i).padStart(5, '0') + '.jpg'))) todo.push(i);
      const effWorkers = Math.min(workers, Math.max(1, todo.length));
      console.log(`${info.frames} frames @ ${info.fps}fps (${info.duration.toFixed(2)}s). ${todo.length} to render, ${effWorkers} worker(s).`);
      const T0 = Date.now(); let done = 0, stopped = false;
      const extraB = (todo.length > 0 && effWorkers > 1) ? await Promise.all(Array.from({ length: effWorkers - 1 }, () => openEngine(chrome, port, qs(QY)))) : [];
      browsers = [b0, ...extraB];
      await Promise.all(browsers.map(async (b, w) => {
        try {
          for (let k = w; k < todo.length; k += browsers.length) {
            if (budget && Date.now() - T0 > budget) { stopped = true; break; }
            const i = todo[k]; save(path.join(dir, String(i).padStart(5, '0') + '.jpg'), await b.evaluate(`ENGINE.frame(${i})`)); done++;
            if (done % 30 === 0) { const el = (Date.now() - T0) / 1000; console.log(`  ${done}/${todo.length}  ${el.toFixed(0)}s elapsed, ~${(el / done * (todo.length - done)).toFixed(0)}s left`); }
          }
        } finally { b.close(); }
      }));
      const left = todo.length - done;
      console.log(stopped || left ? `PAUSED: ${left} frames left — run the same command again to continue.` : `DONE: all ${info.frames} frames in ${dir}`);
    } finally {
      for (const b of browsers) try { b.close(); } catch { }
    }
  } else if (cmd === 'shots') {
    // one video file per shot via direct pipe (WebCodecs H.264 on GPU or binary RGBA), unchanged shots skipped by hash.
    const QY = quality({ fps: defaultFps }); const tag = opt.preview ? 'shots_preview' : 'shots'; const dir = path.join(BUILD, tag); fs.mkdirSync(dir, { recursive: true });
    const hasGpu = await gpuOK(chrome);
    if (!hasGpu && (isMobile || process.env.TERMUX_VERSION)) {
      const hintProj = /\s/.test(projArg) ? `"${projArg}"` : projArg;
      console.log(`tip: CPU SwiftShader active — for ~10-20x faster Hardware GPU @ 720p on Android, use Chrome: node scripts/render.mjs browser ${hintProj}`);
    }
    const canTryWc = hasGpu && !opt.raw && !opt.lossless && !opt.x264 && !opt.crf && !opt.hw;
    const shotsQS = qs({ ...QY, readback: canTryWc ? undefined : 1 });
    const b0 = await openEngine(chrome, port, shotsQS);
    let browsers = [b0];
    try {
      const info = await b0.evaluate('ENGINE.info()');
      fs.writeFileSync(path.join(BUILD, 'info.json'), JSON.stringify(info, null, 1));
      const story = JSON.parse(fs.readFileSync(path.join(PROJ, 'story.json'), 'utf8')); const fps = info.fps; const ev = engineVersion();
      const rw = info.renderWidth, rh = info.renderHeight;
      const wcCodec = canTryWc ? await b0.evaluate('ENGINE.canWebCodecs()') : false;
      const vArgs = wcCodec ? wcCopyArgs(fps) : videoCodecArgs(true);
      const codecSig = (wcCodec ? `wc:${wcCodec}` : vArgs.join(' '));
      const only = opt.only ? String(opt.only).split(',').map(Number) : null;
      const shots = info.shots.map((s, k) => {
        const f0 = Math.ceil(s.start * fps - 1e-6), f1 = k === info.shots.length - 1 ? info.frames : Math.ceil(info.shots[k + 1].start * fps - 1e-6);
        const lines = info.lines.filter(l => l.start >= s.start - 1e-6 && l.start < s.end);
        const hash = hashOf(JSON.stringify([story.shots[k], story.style, story.cast, story.width, story.height, s, lines, QY, ev, fps, codecSig]));
        const n = String(k + 1).padStart(2, '0'); return { k, n, f0, f1, hash, file: path.join(dir, `shot_${n}.mp4`), hfile: path.join(dir, `shot_${n}.hash`) };
      });
      const todo = shots.filter(s => only ? only.includes(s.k + 1) : (opt.force || !fs.existsSync(s.file) || !fs.existsSync(s.hfile) || fs.readFileSync(s.hfile, 'utf8') !== s.hash));
      const reqWorkers = Number(opt.workers || ((isMobile || isLowRam) ? 1 : 3));
      const workers = Math.max(1, Math.min(reqWorkers, todo.length || 1));
      console.log(`${shots.length} shots, ${todo.length} to render (${shots.length - todo.length} unchanged), ${workers} worker(s), ${wcCodec ? `WebCodecs(${wcCodec})` : 'raw-pipe'}, ${JSON.stringify(QY)}`);
      const T0 = Date.now(); let next = 0;
      browsers = todo.length ? [b0, ...(workers > 1 ? await Promise.all(Array.from({ length: workers - 1 }, () => openEngine(chrome, port, shotsQS))) : [])] : (b0.close(), []);
      await Promise.all(browsers.map(async (b) => {
        try {
          while (next < todo.length) {
            const s = todo[next++];
            const t1 = Date.now();
            const args = buildStreamInputArgs(wcCodec, rw, rh, fps);
            args.push(...vArgs);
            if (!wcCodec && !opt.lossless) args.push('-video_track_timescale', '90000', '-g', String(Math.round(fps)));
            args.push(s.file);
            const ps = openPipeStream(port, args);
            const cmdJs = wcCodec
              ? `ENGINE.streamH264(${s.f0}, ${s.f1}, ${JSON.stringify(ps.url)}, {codec:${JSON.stringify(wcCodec)},maxQueue:${isLowRam ? 2 : 4}})`
              : `ENGINE.streamFrames(${s.f0}, ${s.f1}, ${JSON.stringify(ps.url)})`;
            try { await b.evaluate(cmdJs); } catch (err) { ps.abort(); throw err; }
            await ps.finish();
            fs.writeFileSync(s.hfile, s.hash);
            console.log(`  shot ${s.n}: ${s.f1 - s.f0} frames in ${((Date.now() - t1) / 1000).toFixed(1)}s`);
          }
        } finally { b.close(); }
      }));
      fs.writeFileSync(path.join(dir, '.meta.json'), JSON.stringify({ copySafe: !opt.lossless, codecSig, rw, rh, fps, isMobile }));
      console.log(`DONE: ${todo.length} shot(s) in ${((Date.now() - T0) / 1000).toFixed(1)}s -> ${dir}`);
      fs.writeFileSync(path.join(BUILD, 'render.json'), JSON.stringify({ fps: info.fps, frames: info.frames, duration: info.duration, width: info.width, height: info.height }));
    } finally {
      for (const b of browsers) try { b.close(); } catch { }
    }
  } else if (cmd === 'join') {
    const tag = opt.preview ? 'shots_preview' : 'shots'; const dir = path.join(BUILD, tag);
    let info = cachedInfo();
    if (!info) {
      if (!chrome) { console.error('No Chrome/Chromium found. Run scripts/setup.sh, or set CHROME_PATH (or use `render.mjs browser`).'); process.exit(2); }
      const probe = await openEngine(chrome, port, qs({ scale: .25, post: 0, blur: 0, dof: 0, shadow: 'off', lazy: 1 }));
      try { info = await probe.evaluate('ENGINE.info()'); } finally { probe.close(); }
      fs.writeFileSync(path.join(BUILD, 'info.json'), JSON.stringify(info, null, 1));
    }
    const files = info.shots.map((s, k) => path.join(dir, `shot_${String(k + 1).padStart(2, '0')}.mp4`));
    const miss = files.filter(f => !fs.existsSync(f)); if (miss.length) throw new Error(`missing ${miss.length} shot file(s) — run: render.mjs shots${opt.preview ? ' --preview' : ''}`);
    const list = path.join(dir, 'concat.txt'); fs.writeFileSync(list, files.map(concatLine).join('\n'));
    let meta = null; try { meta = JSON.parse(fs.readFileSync(path.join(dir, '.meta.json'), 'utf8')); } catch { }
    const up = (opt.upscale != null && opt.upscale !== true) ? (Number(opt.upscale) || 0) : ((isMobile || meta?.isMobile) && !opt.res ? Math.min(info.width || 720, info.height || 1280) : 0);
    const vfInfo = (meta?.rw && meta?.rh) ? { ...info, renderWidth: meta.rw, renderHeight: meta.rh } : info;
    const vf = upscaleFilter(vfInfo, up);
    const { out } = outputPathOf(info, up);
    const mix = path.join(BUILD, 'mix.wav'); const audio = fs.existsSync(mix) && !opt['no-audio'];
    const canCopy = !vf && !opt.reencode && !opt.x264 && !opt.crf && meta?.copySafe;
    const args = ['-f', 'concat', '-safe', '0', '-i', list]; if (audio) args.push('-i', mix);
    if (canCopy) {
      args.push('-c:v', 'copy', '-movflags', '+faststart');
    } else {
      if (vf) args.push('-vf', vf);
      args.push(...videoCodecArgs(false), '-movflags', '+faststart');
    }
    if (audio) args.push('-c:a', 'aac', '-b:a', '192k', '-shortest'); args.push(out);
    await ffmpeg(args); console.log(`video: ${out}  (${files.length} shots, ${canCopy ? 'stream-copy' : 're-encoded'}, audio: ${audio ? 'yes' : 'no'}${up ? `, upscaled to ${up}p` : ''})`);
    if (opt.clean) cleanProjectBuild();
  } else if (cmd === 'still') {
    const b = await openEngine(chrome, port, qs(quality({ fmt: 'png', lazy: 1 })));
    try {
      const t = Math.max(0, Number(opt.t || 0) || 0);
      const out = (typeof opt.out === 'string' && opt.out.length) ? path.resolve(opt.out) : path.join(BUILD, `still_${t.toFixed(2)}_${opt.res || 720}.png`);
      fs.mkdirSync(path.dirname(out), { recursive: true });
      save(out, await b.evaluate(`ENGINE.frameAt(${t})`)); console.log('still: ' + out);
    } finally { b.close(); }
  } else if (cmd === 'profile') {
    const b = await openEngine(chrome, port, qs(quality({ fps: defaultFps })));
    try {
      const from = Number(opt.from || 0), to = Number(opt.to || 150);
      await b.evaluate(`ENGINE.frame(${from})`); // warm-up
      const r = await b.evaluate(`ENGINE.profile(${from}, ${to})`); const st = await b.evaluate('ENGINE.stats()');
      console.log(JSON.stringify({ quality: quality({ fps: defaultFps }), ...r, scene: st }, null, 1));
    } finally { b.close(); }
  } else if (cmd === 'eval') {
    const b = await openEngine(chrome, port, qs({ scale: .25, post: 0, blur: 0, dof: 0, shadow: 'off', lazy: 1 }));
    try { console.log(JSON.stringify(await b.evaluate(String(opt.js)), null, 1)); } finally { b.close(); }
  }
} catch (e) { console.error(String(e.stack || e)); process.exitCode = 1; }
srv.closeAllConnections?.();
srv.close();
