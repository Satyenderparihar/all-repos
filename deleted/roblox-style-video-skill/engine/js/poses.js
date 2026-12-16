// Pose library. A pose is a flat object of joint values; actions return partial poses that are blended
// over a base loop (idle / walk / run / sit / lie) with smooth fade in/out weights.
import { lerp, clamp, inv, E, noise1 } from './util.js';

export const REST = () => ({
  hipY: 2, hipDY: 0, up: [0, 0, 0], neck: [0, 0, 0], aL: [0, 0, .06], aR: [0, 0, -.06], lL: 0, lR: 0,
  body: [0, 0, 0], bodyY: 0, scale: 1, squash: 1,
});
const ARR = ['up', 'neck', 'aL', 'aR', 'body'];
export function blend(base, over, w) {
  if (w <= 0) return base;
  for (const k in over) {
    if (k.startsWith('_')) continue;
    if (ARR.includes(k)) { for (let i = 0; i < 3; i++) if (over[k][i] != null) base[k][i] = lerp(base[k][i], over[k][i], w); }
    else if (typeof over[k] === 'number') base[k] = lerp(base[k], over[k], w);
  }
  return base;
}
// ---------- base loops: f(time, phase, opts) -> partial pose
export const BASES = {
  idle: (t, ph) => {
    const b = Math.sin(t * 2.1 + ph);
    return { up: [.025 * b, .015 * Math.sin(t * 1.1 + ph), .012 * Math.sin(t * .9 + ph)], aL: [0, 0, .07 + .025 * b], aR: [0, 0, -.07 - .025 * b], neck: [.02 * b, .07 * Math.sin(t * .8 + ph * 2), 0], squash: 1 + .012 * b };
  },
  walk: (t, ph, o = {}) => {
    const f = (o.cadence || 1.7), s = Math.sin((t * f + ph) * Math.PI * 2), c = Math.abs(Math.cos((t * f + ph) * Math.PI * 2)), a = o.amp || .62;
    return { lL: a * s, lR: -a * s, aL: [-a * .95 * s, 0, .07], aR: [a * .95 * s, 0, -.07], hipDY: .1 * c, up: [.05, .07 * s, .03 * s], neck: [.02 * c, -.04 * s, 0], squash: 1 - .035 * (1 - c) };
  },
  run: (t, ph) => {
    const s = Math.sin((t * 2.8 + ph) * Math.PI * 2), c = Math.abs(Math.cos((t * 2.8 + ph) * Math.PI * 2));
    return { lL: 1.05 * s, lR: -1.05 * s, aL: [-1.15 * s, 0, .12], aR: [1.15 * s, 0, -.12], hipDY: .22 * c, up: [.26, .1 * s, .05 * s], neck: [-.06, -.05 * s, 0], squash: 1 - .055 * (1 - c) };
  },
  sit: (t, ph, o = {}) => ({ ...BASES.idle(t, ph), lL: -Math.PI / 2, lR: -Math.PI / 2, hipY: (o.seat ?? 1.35) + .5, up: [-(o.recline || 0) + .02 * Math.sin(t * 2.1 + ph), 0, 0], squash: 1 }),
  lie: (t, ph, o = {}) => ({ body: [-Math.PI / 2, 0, 0], bodyY: (o.bed ?? 0) + .5, hipY: 0, up: [0, 0, 0], aL: [0, 0, .15], aR: [0, 0, -.15], neck: [.05 * Math.sin(t * .7 + ph), 0, 0], hipDY: 0, squash: 1 }),
  float: (t, ph) => ({ ...BASES.idle(t, ph), hipDY: .32 + .22 * Math.sin(t * 2 + ph), aL: [-.35 + .15 * Math.sin(t * 2.5 + ph), 0, .35], aR: [-.35 + .15 * Math.cos(t * 2.5 + ph), 0, -.35] }),
};
// helpers
const pulse = (u, a = .15, b = .85) => Math.min(inv(0, a, u), 1 - inv(b, 1, u));
// ---------- actions: f(localTime, u(0..1), params, ctx) -> partial pose (+ optional _events)
// ctx: { t, dur, ph }
export const ACTIONS = {
  grow: (lt, u) => ({ squash: 1 + .06 * Math.sin(Math.PI * u) }),
  shrink: (lt, u) => ({ squash: 1 - .08 * Math.sin(Math.PI * u) }),
  clap: (lt, u, p) => { const rate = p.rate || 4.5, high = !!p.high; const g = .5 + .5 * Math.cos(2 * Math.PI * rate * Math.max(0, lt - .1)); const yaw = lerp(.22, .6, g); const x = high ? -2.55 : -1.38; return { aL: [x, -yaw, 0], aR: [x, yaw, 0], squash: 1 - .03 * (1 - g) }; },
  wave: (lt, u, p) => { const s = Math.sin(lt * 12); const arm = p.arm === 'L' ? 'aL' : 'aR', sg = p.arm === 'L' ? 1 : -1; return { [arm]: [-2.75, 0, sg * (.35 + .32 * s)], neck: [0, 0, sg * .09], up: [0, 0, sg * .04 * s] }; },
  point: (lt, u, p) => { const arm = p.arm === 'L' ? 'aL' : 'aR'; const d = p.dir || 'forward'; const v = { forward: [-1.55, 0, 0], up: [-2.9, 0, 0], left: [-1.5, .9, 0], right: [-1.5, -.9, 0], side: [0, 0, (p.arm === 'L' ? 1 : -1) * 1.5] }[d] || [-1.55, 0, 0]; return { [arm]: v, up: [.06, d === 'left' ? .18 : d === 'right' ? -.18 : 0, 0] }; },
  cheer: (lt) => { const b = Math.abs(Math.sin(lt * 9)); return { aL: [-2.9, 0, .35 + .18 * b], aR: [-2.9, 0, -.35 - .18 * b], hipDY: .38 * b, neck: [-.15, 0, 0], squash: 1 + .07 * b }; },
  jump: (lt, u) => {
    const h = Math.sin(Math.PI * clamp(inv(.12, .88, u)));
    const sq = u < .12 ? lerp(1, .84, u / .12) : u > .88 ? lerp(1.06, .86, (u - .88) / .12) : 1 + .12 * h;
    return { hipDY: 2.35 * h, lL: -.55 * h, lR: -.32 * h, aL: [-2.65 * h, 0, .32], aR: [-2.65 * h, 0, -.32], squash: sq };
  },
  dance: (lt) => { const s = Math.sin(lt * 8), c = Math.cos(lt * 8); return { aL: [-1.6 + .95 * s, 0, .42], aR: [-1.6 - .95 * s, 0, -.42], up: [0, .28 * c, .14 * s], hipDY: .18 * Math.abs(s), lL: .28 * s, lR: -.28 * s, neck: [0, -.22 * c, .12 * s], squash: 1 + .05 * Math.abs(s) }; },
  bow: (lt, u) => { const k = Math.sin(Math.PI * clamp(u * 1.1)); return { up: [.82 * k, 0, 0], aL: [-.2 * k, 0, .15], aR: [-.2 * k, 0, -.15], squash: 1 - .04 * k }; },
  slam: (lt, u, p) => {
    const n = p.times || 1, seg = 1 / n, k = (u % seg) / seg; const raise = E.out(inv(0, .45, k)), down = E.in(inv(.45, .6, k));
    const impact = k > .58 && k < .75 ? Math.sin(((k - .58) / .17) * Math.PI) : 0;
    const x = lerp(lerp(-.4, -2.75, raise), -.95, down); const arm = p.arm === 'L' ? 'aL' : 'aR';
    return { [arm]: [x, p.arm === 'L' ? -.25 : .25, 0], neck: [.12 * down, 0, 0], up: [.1 * impact, 0, 0], squash: 1 + .06 * raise - .1 * impact };
  },
  facepalm: (lt) => ({ aR: [-2.55, .55, 0], neck: [.3, 0, 0], up: [.08, 0, 0], aL: [0, 0, .1 + .03 * Math.sin(lt * 3)] }),
  shrug: (lt, u) => { const k = Math.sin(Math.PI * clamp(u * 1.2)); return { aL: [-.4, 0, .78 * k + .1], aR: [-.4, 0, -.78 * k - .1], neck: [0, 0, .18 * k], up: [0, 0, 0], squash: 1 + .04 * k }; },
  think: (lt) => ({ aR: [-2.2, .8, 0], aL: [-.9, -.6, 0], neck: [-.1, .2, .12], up: [0, .05, 0] }),
  yawn: (lt, u) => { const k = Math.sin(Math.PI * clamp(u)); return { aL: [-2.95 * k, 0, .3], aR: [-2.95 * k, 0, -.3], up: [-.18 * k, 0, 0], neck: [-.3 * k, 0, 0], squash: 1 + .06 * k, _face: u > .08 && u < .85 ? 'yawn' : null }; },
  stretch: (lt, u) => { const k = Math.sin(Math.PI * clamp(u)); return { aL: [-3.0 * k, 0, .2], aR: [-3.0 * k, 0, -.2], up: [-.12 * k, 0, 0], hipDY: .12 * k, squash: 1 + .09 * k }; },
  tremble: (lt) => { const j = Math.sin(lt * 70) * .035, j2 = Math.sin(lt * 57 + 1) * .03; return { up: [j2, 0, j], neck: [0, 0, j * 1.5], aL: [-1.05 + j, -.1, .1], aR: [-1.05 - j, .1, -.1] }; },
  shake: (lt) => { const j = Math.sin(lt * 70) * .04; return { up: [0, 0, j], neck: [0, 0, j * 1.5], body: [0, 0, j * .3] }; },
  scared: (lt) => { const j = Math.sin(lt * 60) * .04; return { aL: [-2.3 + j, -.55, 0], aR: [-2.3 - j, .55, 0], up: [-.18, 0, j], neck: [-.1, 0, j], lL: .1, lR: -.1 }; },
  cry: (lt) => { const s = Math.sin(lt * 14) * .05; return { aL: [-2.45, -.62, 0], aR: [-2.45, .62, 0], neck: [.35, 0, 0], up: [.15 + s, 0, 0] }; },
  laugh: (lt) => { const s = Math.abs(Math.sin(lt * 11)); return { up: [-.22 - .08 * s, 0, 0], aL: [-.5, -.7, 0], aR: [-.5, .7, 0], neck: [-.25, 0, 0], hipDY: .06 * s, squash: 1 + .04 * s }; },
  nod: (lt) => ({ neck: [.24 * Math.sin(lt * 9), 0, 0] }),
  headshake: (lt) => ({ neck: [0, .38 * Math.sin(lt * 10), 0] }),
  look: (lt, u, p) => ({ neck: [p.down || 0, p.yaw ?? .5, 0], up: [0, (p.yaw ?? .5) * .3, 0] }),
  talk: (lt) => { const s = Math.sin(lt * 5.3), c = Math.sin(lt * 3.1 + 1); return { aR: [-.9 - .35 * s, .25, -.1], aL: [-.35 + .2 * c, 0, .15], neck: [.04 * Math.sin(lt * 7), .1 * c, 0], _talk: true }; },
  hold: (lt, u, p) => { const arm = p.arm === 'L' ? 'aL' : 'aR'; return { [arm]: [p.up ? -2.7 : -1.0, 0, 0] }; },
  show: () => ({ aR: [-1.7, .35, 0], aL: [-1.7, -.35, 0] }),
  fall: (lt, u, p) => { const k = E.in(clamp(u * 1.6)); const dir = p.dir === 'forward' ? 1 : -1; return { body: [dir * Math.PI / 2 * k, 0, 0], bodyY: .5 * k, aL: [-2.6 * k, 0, .4], aR: [-2.6 * k, 0, -.4], squash: k > .85 ? .88 : 1, _face: k > .3 ? (p.face || 'dead') : null }; },
  faint: (lt, u, p) => ACTIONS.fall(lt, u, { ...p, face: 'dizzy' }),
  spin: (lt, u) => ({ body: [0, Math.PI * 2 * E.inout(u), 0], squash: 1 + .05 * Math.sin(Math.PI * u) }),
  panic: (lt) => { const s = Math.sin(lt * 22), c = Math.cos(lt * 19); return { aL: [-2.4 + .6 * s, 0, .6], aR: [-2.4 - .6 * c, 0, -.6], lL: .6 * Math.sin(lt * 20), lR: -.6 * Math.sin(lt * 20), hipDY: .14 * Math.abs(s), neck: [0, .3 * c, 0] }; },
  salute: () => ({ aR: [-2.6, .62, -.2], neck: [-.05, 0, 0] }),
  flex: (lt) => { const s = .1 * Math.sin(lt * 10); return { aL: [-.3, 0, 1.6 + s], aR: [-.3, 0, -1.6 - s], up: [-.05, 0, 0], neck: [-.1, 0, 0], squash: 1.03 }; },
  type: (lt) => ({ aL: [-1.25 + .07 * Math.sin(lt * 26), -.25, 0], aR: [-1.25 + .07 * Math.sin(lt * 26 + 2), .25, 0], neck: [.15, 0, 0] }),
  eat: (lt) => { const k = .5 + .5 * Math.sin(lt * 7); return { aR: [lerp(-1.3, -2.45, k), .5 * k, 0], neck: [-.05, 0, 0], _talk: true }; },
  sneak: (lt) => { const s = Math.sin(lt * 7); return { up: [.35, 0, 0], aL: [-.9, -.3, 0], aR: [-.9, .3, 0], hipY: 1.75, lL: .35 * s, lR: -.35 * s }; },
  kneel: () => ({ hipY: 1.1, lL: -1.4, lR: .3, up: [.1, 0, 0] }),
  hug: () => ({ aL: [-1.5, -.7, 0], aR: [-1.5, .7, 0], up: [.1, 0, 0] }),
  sleepstand: (lt) => ({ neck: [.38 + .04 * Math.sin(lt * 1.6), 0, .1], up: [.08, 0, 0], aL: [0, 0, .04], aR: [0, 0, -.04], _face: 'asleep' }),
  // ---------- extraordinary viral actions
  scroll: (lt) => {
    const flick = Math.max(0, Math.sin(lt * 6.5)) ** 4;
    return { aR: [-1.55 - .22 * flick, .35, -.05], aL: [-1.35, -.3, .1], neck: [.32, .05 * Math.sin(lt * 2.4), 0], up: [.1, 0, .03 * Math.sin(lt * 2.1)] };
  },
  doomscroll: (lt) => ACTIONS.scroll(lt),
  backflip: (lt, u) => {
    const h = Math.sin(Math.PI * clamp(inv(.1, .9, u)));
    const rot = -Math.PI * 2 * E.inout(clamp(inv(.12, .88, u)));
    const sq = u < .1 ? lerp(1, .8, u / .1) : u > .9 ? lerp(1.08, .82, (u - .9) / .1) : 1 + .1 * h;
    return { hipDY: 3.1 * h, body: [rot, 0, 0], bodyY: 1.2 * h, aL: [-2.4 * h, 0, .4], aR: [-2.4 * h, 0, -.4], lL: -.7 * h, lR: -.7 * h, squash: sq };
  },
  flip: (lt, u) => ACTIONS.backflip(lt, u),
  shockjump: (lt, u) => {
    const h = Math.sin(Math.PI * clamp(u));
    const jit = Math.sin(lt * 40) * .12;
    return { hipDY: 1.8 * h, aL: [-2.85, -.4, .6 + jit], aR: [-2.85, .4, -.6 - jit], lL: -.65 * h, lR: .4 * h, up: [-.16 * h, 0, jit * .4], squash: 1 + .16 * h, _face: 'shock' };
  },
  startle: (lt, u) => ACTIONS.shockjump(lt, u),
  mindblown: (lt, u) => {
    const k = E.back(clamp(u * 2.2));
    return { aL: [-2.4 * k, -.8 * k, .8 * k], aR: [-2.4 * k, .8 * k, -.8 * k], up: [-.18 * k, 0, 0], neck: [-.2 * k, 0, 0], squash: 1 + .08 * Math.sin(Math.PI * clamp(u * 2)), _face: 'shock' };
  },
  dab: (lt, u) => {
    const k = E.back(clamp(u * 2.8));
    return { aL: [-1.4 * k, 1.15 * k, .15], aR: [-2.55 * k, 0, -1.1 * k], neck: [.32 * k, -.55 * k, .2 * k], up: [.1 * k, -.2 * k, 0], squash: 1 + .05 * Math.sin(Math.PI * clamp(u * 2)) };
  },
  victory: (lt) => { const b = Math.abs(Math.sin(lt * 7)); return { aL: [-2.95, -.2, .45], aR: [-2.95, .2, -.45], hipDY: .25 * b, lL: -.2 * b, lR: .2 * b, squash: 1 + .06 * b, _face: 'cool' }; },
  tiptoe: (lt) => {
    const s = Math.sin(lt * 10);
    return { hipY: 2.15, hipDY: .14 * Math.abs(s), lL: .75 * s, lR: -.75 * s, aL: [-.7, -.2, .35 + .15 * s], aR: [-.7, .2, -.35 - .15 * s], up: [.22, .12 * s, 0], neck: [-.12, .18 * Math.sin(lt * 3.5), 0] };
  },
  stomp: (lt, u) => {
    const k = clamp(u * 2); const lift = k < .5 ? E.out(k * 2) : 1 - E.in((k - .5) * 2);
    const hit = k >= .5 ? Math.sin(clamp((k - .5) * 4) * Math.PI) : 0;
    return { lR: -1.1 * lift, hipDY: .18 * lift - .12 * hit, aL: [-.7 * lift, 0, .25], aR: [-.7 * lift, 0, -.25], up: [.15 * hit, 0, 0], squash: 1 - .12 * hit };
  },
  levitate: (lt) => ({ hipDY: 1.5 + .35 * Math.sin(lt * 3.2), up: [-.12, 0, .06 * Math.sin(lt * 2)], aL: [-.9 + .2 * Math.sin(lt * 3), 0, .6], aR: [-.9 + .2 * Math.cos(lt * 3), 0, -.6], lL: .2 * Math.sin(lt * 2.5), lR: -.2 * Math.sin(lt * 2.5), _face: 'surprised' }),
  wipeout: (lt, u) => {
    const k = E.out(clamp(u));
    return { body: [-Math.PI * 1.5 * k, Math.PI * 2 * k, .4 * k], bodyY: 1.4 * Math.sin(Math.PI * k), aL: [-2.8, 0, .8], aR: [-2.8, 0, -.8], lL: .6, lR: -.6, _face: 'dizzy' };
  },
  pose: (lt, u, p) => p.pose || {},
};
export const ACTION_NAMES = Object.keys(ACTIONS);
export function clapTimes(t0, dur, rate = 4.5) { const out = []; for (let k = 0; ; k++) { const tt = t0 + .1 + k / rate; if (tt > t0 + dur - .02) break; out.push(tt); } return out; }
export function slamTimes(t0, dur, times = 1) { const out = []; for (let i = 0; i < times; i++) out.push(t0 + dur * (i + .6) / times); return out; }
export { pulse, noise1 };

// apply pose to rig (supports squash & stretch while keeping ground contact steady)
export function applyPose(c, P) {
  const L = c.legLen ?? 1;
  const sq = Math.max(.55, Math.min(1.5, P.squash ?? 1));
  const xz = 1 / Math.sqrt(sq);
  c.hips.position.y = P.hipY + P.hipDY + (L - 1) * 2 * (P.hipY > 1.5 ? 1 : .15);
  c.upper.rotation.set(P.up[0], P.up[1], P.up[2]);
  c.neck.rotation.set(P.neck[0], P.neck[1], P.neck[2]);
  c.armL.rotation.set(P.aL[0], P.aL[1], P.aL[2]); c.armR.rotation.set(P.aR[0], P.aR[1], P.aR[2]);
  c.legL.rotation.x = P.lL; c.legR.rotation.x = P.lR;
  c.body.rotation.set(P.body[0], P.body[1], P.body[2]); c.body.position.y = P.bodyY;
  const s = Math.max(.001, P.scale);
  c.root.scale.set(s * xz, s * sq, s * xz);
}
