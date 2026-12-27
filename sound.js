// TOOT LAB — every sound is computed, nothing is recorded.
// Real toots are trains of small explosions: pressure forces closed muscle open, gas cracks out, the muscle slaps shut. Measurements of about
// seventy recorded ones gave the ranges used here: 30 to 690 flaps a second, 0.1 to 5.6 seconds, from an even, round note (rough = 0)
// to a ragged tear full of hiss up to 3000 Hz (rough = 1).
function chance(seed) {
  let s = (seed || 1) >>> 0; const rnd = () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296), gauss = () => (rnd() + rnd() + rnd() + rnd() - 2) * 1.7;
  const drift = (rate, D) => { const G = Array.from({ length: Math.ceil((D + .7) * rate) + 4 }, gauss); return (x) => { const p = Math.max(0, x) * rate, i = Math.floor(p), f = p - i, k = f * f * (3 - 2 * f); return G[i] * (1 - k) + G[i + 1] * k; }; };
  return { rnd, gauss, drift };
}
const clip = (x, a, b) => Math.max(a, Math.min(b, x));
// when the opening lets gas through: [start, end, pitch, strength]
function pockets(t, rnd, gauss) {
  const D = t.dur, P = [];
  if (t.move === 'encore') { const a = Math.max(D * .5, D - .62); P.push([0, a, 1, 1], [a + .22 + rnd() * .1, D, 1.3 + rnd() * .4, .75]); }
  else if (t.move === 'sputter') { let x = 0; for (let i = 0; i < 5 && x < D * .55; i++) { const L = .025 + i * .012 + rnd() * .015; P.push([x, x + L, .8 + rnd() * .15, .5 + i * .08]); x += L + .13 - i * .02 + rnd() * .05; } P.push([x, Math.max(D, x + .1), 1, 1]); }
  else if (t.morse) for (let x = 0; x < D - .04;) { const L = rnd() < .45 ? .17 + rnd() * .06 : .05 + rnd() * .02; P.push([x, Math.min(D, x + L), 1, .9]); x += L + .07 + rnd() * .02; }
  else if (t.move === 'stutter') for (let x = 0; x < D - .03;) { const L = .045 + rnd() * .05, u = x / D; P.push([x, Math.min(D, x + L), 1 + gauss() * .07 + u * .15, .75 + rnd() * .35]); x += L + .028 + rnd() * .035 + u * .03; }
  else if (t.tail) { const m = D - .55; P.push([0, m, 1, 1]); for (let i = 0, x = m + .13 + rnd() * .05; i < 4 && x < D - .02; i++) { P.push([x, Math.min(D, x + .03 + rnd() * .03), 1.25 + rnd() * .5, .55 - i * .1]); x += .11 + rnd() * .07; } }
  else { let c = 0; const w = Array.from({ length: t.bursts || 1 }, () => .45 + rnd()), W = w.reduce((a, b) => a + b, 0); w.forEach((v, i) => { const L = v / W * D, gap = i < w.length - 1 ? Math.min(L * .4, .025 + rnd() * .07) : 0; P.push([c, c + L - gap, 1 + gauss() * .09, .75 + rnd() * .35]); c += L; }); }
  return P;
}
// how the pitch travels while the muscle moves
function glide(move, u, x, leap) {
  switch (move) {
    case 'loosen': return 1.5 - Math.pow(u, .8);
    case 'tighten': return .72 + .3 * u + 1.35 * u * u * u;
    case 'wobble': return 1 + .28 * Math.sin(x * 24);
    case 'shiver': return 1 + .16 * Math.sin(x * 53);
    case 'laser': return 2.3 - 1.9 * Math.pow(u, .6);
    case 'crack': return u < leap[0] ? 1 + .1 * u : u < leap[1] ? leap[2] : .7;
    default: return 1.12 - leap[3] * Math.pow(u, .7);                // the tank empties, pressure drops, the flaps slow down
  }
}
const TISSUE = [[165, .05, 1.2, .7], [290, .08, 1.5, 1], [540, .1, 2.2, .9], [950, .12, 2.4, 1.1], [1500, .1, 2.6, 1.3], [2300, .08, 2.6, 2.4], [3000, .06, 3, 1.5], [4700, .05, 2.4, 1.1]];  // frequency, drift, sharpness, level
function synthToot(t, sr = 44100) {
  if (t.burp && !t.silent) return synthBurp(t, sr);
  const { rnd, gauss, drift } = chance(t.seed), D = t.dur, nd = Math.floor(D * sr), n = nd + Math.floor(.42 * sr), TAU = 2 * Math.PI, R0 = t.rough ?? .4;
  const out = new Float32Array(n), src = new Float32Array(n), slow = drift(3, D), mid = drift(9, D), fast = drift(24, D), wildly = drift(5, D), body = drift(2.5, D), swell = drift(6, D);
  if (t.silent) {                                                  // no flutter: only breathy, uneven hiss and a few faint ticks
    let lp = 0; for (let i = 0; i < nd; i++) { const x = i / sr, e = Math.sin(Math.PI * Math.min(1, x / D * 1.04)) * clip(.75 + .3 * swell(x) + .2 * fast(x), .1, 1.4); lp += .5 * ((rnd() * 2 - 1) - lp); src[i] = lp * e; }
    for (let k = 0; k < 5; k++) { const i0 = Math.floor(rnd() * nd * .9); for (let i = 0; i < 90; i++) src[i0 + i] += (rnd() * 2 - 1) * Math.exp(-i / 18) * .7; }
  } else {
    const P = pockets(t, rnd, gauss), a1 = .3 + rnd() * .25, leap = [a1, Math.min(.93, a1 + .25 + rnd() * .3), 1.9 + rnd() * .8, .1 + rnd() * .5], air = new Float32Array(n), attack = .006 + .02 * (1 - t.push), release = t.tight > .6 ? .03 : .08;
    const force = (x, p) => p[3] * Math.min(1, .25 + (x - p[0]) / attack) * Math.min(1, (p[1] - x) / Math.min(release, (p[1] - p[0]) * .5)) * (1 - .55 * x / D) * (t.move === 'shiver' ? .62 + .38 * Math.sin(x * 53 + 1) : 1) * clip(1 + .26 * swell(x) + .1 * fast(x), .3, 1.5);
    const crack = (x, A, w, blow) => {                             // one flap: a push of air, then a rush of hiss
      const i0 = Math.floor(x * sr), W = w * sr, B = blow * sr, g = A * Math.pow(.0004 / w, .45);
      for (let i = 0; i < W * 7 && i0 + i < n; i++) src[i0 + i] += g * (i / W) * Math.exp(1 - i / W);
      for (let i = 0; i < B * 4 && i0 + i < n; i++) air[i0 + i] += A * Math.min(1, i / (sr * .0006)) * Math.exp(-i / B);
    };
    let k = 0;
    for (let x = .003; x < D;) {
      while (k < P.length && x >= P[k][1]) k++; const p = P[k]; if (!p) break; if (x < p[0]) { x = p[0]; continue; }
      const F = force(x, p); if (F < .03) { x += .002; continue; }
      const u = x / D, dying = t.tight > .6 || t.move === 'stutter' ? 0 : clip((u - .72) / .28, 0, 1), r = clip(R0 + .2 * wildly(x) + .35 * dying, 0, 1);
      const f = clip(t.pitch * p[2] * glide(t.laser ? 'laser' : t.move, u, x, leap) * (.8 + .22 * F) * (.75 + .25 * Math.min(1, (x - p[0]) / .03)) * (1 + .06 * slow(x) + .035 * mid(x)) * (1 - .45 * dying * dying), 16, 900), T0 = 1 / f;
      const A = Math.pow(F, .9) * clip(1 + gauss() * (.03 + .22 * r), .25, 1.8); crack(x, A, Math.min(T0 * .17, .0011) * (1 - .78 * r) + .0001, Math.min(T0 * .45, .0035));
      if (rnd() < .4 * r) crack(x + T0 * (.25 + .4 * rnd()), A * (.25 + .45 * rnd()), .00018, .0015);   // the two sides flap out of step
      if (rnd() < t.water * .35) { const b = 320 + 900 * rnd(), L = sr * (.008 + .016 * rnd()), z = A * t.water * (.3 + .35 * rnd()), i1 = Math.floor(x * sr); let ph = 0; for (let i = 0; i < L * 3 && i1 + i < n; i++) { ph += b * (1 + .55 * i / L) / sr; out[i1 + i] += Math.sin(ph * TAU) * Math.exp(-i / L) * Math.min(1, i / 30) * z * .5; } }  // a bubble bursting
      let T = T0 * clip(1 + gauss() * (.008 + .27 * r), .45, 2); if (rnd() < .09 * r * r + .1 * t.water + .16 * dying) T *= 1.4 + rnd(); x += T;
    }
    if (t.leak) for (let i = 0; i < nd; i++) air[i] += .55 * Math.min(1, i / 2000, (nd - i) / 3000) * clip(.8 + .3 * swell(i / sr), .2, 1.3);          // gas also slips past without flapping
    const wet = .5 * t.water; for (let i = 0; i < n; i++) if (air[i] > 1e-5) { const w = rnd() * 2 - 1; src[i] += w * air[i] * (.07 + .5 * R0 + wet * .3); }
  }
  // soft tissue around the opening, ringing a little and never holding still
  const res = (F, q, gain, from = src) => { let a = 0, b = 0, g = 0, k = 1 / q, d = 1; for (let i = 0; i < n; i++) { if (i % 48 === 0) { g = Math.tan(Math.PI * clip(F(i / sr), 60, 9000) / sr); d = 1 / (1 + g * (g + k)); } const v3 = from[i] + 1e-9 - b, v1 = d * (a + g * v3), v2 = b + g * v1; a = 2 * v1 - a; b = 2 * v2 - b; out[i] += v1 * k * gain; } };
  const size = .88 + rnd() * .24;
  if (t.silent) { res((x) => 1150 * (1 + .12 * body(x)), 1.4, .8); res((x) => 2900 * (1 + .1 * body(x)), 1.6, .8); res(() => 5200, 1.5, .4); }
  else { const k = size * (.9 + .3 * t.tight), h = .5 + .5 * R0, m = (f, a) => (x) => f * k * (1 + a * body(x) + .05 * mid(x)); for (const [f, a, q, g] of TISSUE) res(m(f, a), q, f < 600 ? g : g * h); }
  // seat
  if (t.seat === 'cushion') { const a = 1 - Math.exp(-TAU * 620 / sr); let y1 = 0, y2 = 0; for (let i = 0; i < n; i++) { y1 += a * (out[i] - y1); y2 += a * (y1 - y2); out[i] = y2; } }
  if (t.seat === 'chair') { const dry = out.slice(); res(() => 238, 11, 1.1, dry); res(() => 515, 12, .8, dry); res(() => 1120, 12, .45, dry); }
  if (t.seat === 'bath') {                                         // water swallows the buzz; each bubble rings like a small bell, the bigger the lower
    const a = 1 - Math.exp(-TAU * 260 / sr); let y1 = 0, y2 = 0, p = 0; for (let i = 0; i < n; i++) { y1 += a * (out[i] - y1); y2 += a * (y1 - y2); out[i] = y2; p += y2 * y2; } p = Math.sqrt(p / nd) * (t.silent ? 5 : 3.4);
    for (let x = .01; x < D + .12;) {
      const f = 130 + 520 * Math.pow(rnd(), 1.7), L = Math.floor(sr * (.05 + 14 / f)), i0 = Math.floor(x * sr), z = p * (.5 + .7 * rnd()) * Math.pow(200 / f, .3); let ph = 0;
      for (let i = 0; i < L && i0 + i < n; i++) { const u = i / L; ph += f * (1 + .7 * u * u) / sr; out[i0 + i] += z * Math.sin(ph * TAU) * Math.min(1, i / 60) * Math.exp(-4.5 * u); }
      const top = i0 + Math.floor(sr * .05); for (let i = 0; i < 700 && top + i < n; i++) out[top + i] += z * .16 * (rnd() * 2 - 1) * Math.exp(-i / 160);          // and breaks at the surface
      x += (.045 + .09 * rnd()) * (1.5 - .8 * t.push);
    }
  }
  // small tiled room
  const wet = t.seat === 'cushion' ? .05 : .12, tail = new Float32Array(n);
  for (const [ms, fb] of [[29.7, .62], [37.1, .6], [41.1, .57], [43.7, .55]]) { const L = Math.floor(ms / 1000 * sr), B = new Float32Array(L); let j = 0, d = 0; for (let i = 0; i < n; i++) { const y = B[j]; d += .45 * (y - d); B[j] = out[i] + d * fb; tail[i] += y; if (++j === L) j = 0; } }
  let hp = 0, sq = 0, c = 0, m = 1e-6; for (let i = 0; i < n; i++) { const v = out[i] + tail[i] * wet; hp += .012 * (v - hp); out[i] = v - hp; }
  for (let i = 0; i < nd; i++) if (Math.abs(out[i]) > 1e-4) { sq += out[i] * out[i]; c++; } const r = Math.sqrt(sq / Math.max(1, c)) || 1; for (let i = 0; i < n; i++) { out[i] = Math.tanh(out[i] / r * .12); m = Math.max(m, Math.abs(out[i])); }
  const vol = Math.min(.92, (t.silent ? .13 : .5 + .5 * t.push) * (t.seat === 'cushion' ? .55 : 1)); for (let i = 0; i < n; i++) out[i] = out[i] / m * vol * Math.min(1, (n - i) / 900);
  return out;
}
// Burps have their own voice, matched to measurements of real ones: the throat flaps slowly (about 30 to 80 times a second) and
// very unevenly, each flap is a rough crack of air, and the throat and mouth ring at about 550, 1500, 2600 and 3700 Hz. Almost no bass.
function synthBurp(t, sr = 44100) {
  const D = t.dur, { rnd, gauss, drift: drifting } = chance(t.seed), drift = (rate) => drifting(rate, D);
  const nd = Math.floor(D * sr), n = nd + Math.floor(.4 * sr), TAU = 2 * Math.PI;
  const slow = drift(2.5), swell = drift(6), quick = drift(17), tongue = drift(3), jaw = drift(4), shut = t.mouth === 'closed', wide = t.mouth === 'wide';

  // when gas is coming up: one belch, a belch and an afterthought, or a few fizzy waves
  const waves = [], bleat = (x) => t.move === 'shiver' ? .6 + .4 * Math.sin(x * 47) : 1, a1 = .3 + rnd() * .2, leap = [a1, a1 + .3 + rnd() * .2, 1.9 + rnd() * .7]; if (t.move === 'stutter' || t.move === 'sputter') for (const p of pockets(t, rnd, gauss)) waves.push([p[0], p[1], p[3]]); else if (t.hic) waves.push([0, .07, 1.1], [.24, D, 1]); else if (t.move === 'encore') { const a = Math.max(D * .5, D - .6); waves.push([0, a, 1], [a + .2 + rnd() * .08, D, .75]); }
  else { let c = 0; for (let i = 0; i < t.bursts; i++) { const L = D / t.bursts * (i === t.bursts - 1 ? 1 : .8 + rnd() * .3), e = i === t.bursts - 1 ? D : c + L; waves.push([c, e - (i < t.bursts - 1 ? .03 + rnd() * .04 : 0), .8 + rnd() * .3]); c = e; } }
  const force = (x) => bleat(x) * push(x), push = (x) => { const w = waves.find((w) => x >= w[0] && x < w[1]); if (!w) return 0; const a = x - w[0], b = w[1] - x, u = a / (w[1] - w[0]); return w[2] * Math.min(1, .35 + a / .05) * Math.min(1, b / Math.min(t.cut ? .025 : .07, (w[1] - w[0]) * .4)) * (.95 + .1 * u) * clip(1 + .3 * swell(x) + .13 * quick(x), .3, 1.7); };
  const tune = (x) => { const u = x / D; if (t.hic && x < .1) return 2.6; switch (t.move) { case 'shiver': return 1.15 + .18 * Math.sin(x * 47 + 1); case 'loosen': return 1.45 - .8 * u; case 'tighten': return .75 + .85 * u * u; case 'wobble': return 1 + .35 * Math.sin(x * TAU * 4.2); case 'crack': return u < leap[0] ? 1 : u < leap[1] ? leap[2] : .8; default: return .9 + .25 * Math.sin(Math.PI * Math.min(1, u * 1.2)); } };

  // the flaps: each one cracks open, then hisses while the gas rushes through
  const src = new Float32Array(n), air = new Float32Array(n);
  const crack = (x, A) => {
    const i0 = Math.floor(x * sr), bite = sr * (.00022 + .00025 * rnd()), blow = sr * (.0045 + .005 * rnd()), rise = sr * .0012;
    for (let i = 0; i < bite * 7 && i0 + i < n; i++) src[i0 + i] += A * (i / bite) * Math.exp(1 - i / bite) * (.75 + .5 * (rnd() - .5));
    for (let i = 0; i < blow * 5 && i0 + i < n; i++) air[i0 + i] += A * Math.min(1, i / rise) * Math.exp(-i / blow);
  };
  for (let x = .004; x < D;) {
    const P = force(x); if (P < .04) { x += .004; continue; }
    const T0 = 1 / clip(t.pitch * tune(x) * (.8 + .22 * P) * (1 + .13 * slow(x)), 18, 170), A = Math.pow(P, .9) * clip(1 + .24 * gauss(), .35, 1.7);
    crack(x, A); if (rnd() < .42) crack(x + T0 * (.28 + .34 * rnd()), A * (.3 + .4 * rnd()));       // the two lips of the muscle rarely meet at once
    x += T0 * clip(1 + .25 * gauss(), .5, 1.9);
  }
  const blub = (x, f, f2, len, z) => { const i0 = Math.floor(x * sr), L = Math.floor(len * sr); let ph = 0; for (let i = 0; i < L && i0 + i < n; i++) { const u = i / L; ph += (f + (f2 - f) * u) / sr; extra[i0 + i] += Math.sin(ph * TAU) * Math.sin(Math.PI * Math.min(1, u * 3) / 2) * Math.pow(1 - u, 1.5) * z; } }, extra = new Float32Array(n);
  if (t.gurgle) for (let x = .02; x < D; x += .035 + rnd() * .07) blub(x, 240 + 260 * rnd(), 480 + 520 * rnd(), .03 + .04 * rnd(), (.5 + .6 * rnd()) * force(x));      // liquid in the pipe
  if (t.cut) { blub(D + .03, 420, 170, .07, .8); blub(D + .12, 190, 330, .05, .5); }                                      // lips shut, gulp
  let lp = 0; for (let i = 0; i < n; i++) { const w = rnd() * 2 - 1; lp += .75 * (w - lp); src[i] = src[i] * .6 + lp * (air[i] + .1 * force(i / sr)) * 1.25; }

  // throat and mouth, one resonance after the other as in a real voice
  let out = src; const size = (t.growl ? .8 : .95) + rnd() * .12;
  const ring = (F, bw) => { const y = new Float32Array(n); let y1 = 0, y2 = 0, a = 0, b = 0, c = 0; for (let i = 0; i < n; i++) { if (i % 32 === 0) { const f = clip(F(i / sr), 90, 9000), r = Math.exp(-Math.PI * bw / sr); c = -r * r; b = 2 * r * Math.cos(TAU * f / sr); a = 1 - b - c; } const v = a * out[i] + b * y1 + c * y2; y2 = y1; y1 = y[i] = v; } out = y; };
  const path = (a, m, z) => (x) => { const u = clip(x / D, 0, 1), k = Math.min(1, u / .22), e = clip((u - .65) / .35, 0, 1); return (a + (m - a) * k + (z - m) * e) * size; };
  const turn = rnd(), vowel = (hold, opens, closes) => path(...(turn < .4 ? hold : turn < .82 ? opens : closes));      // real ones mostly hold their vowel or open it: “euh-AAH”
  const f1 = shut ? path(280, 300, 260) : wide ? vowel([500, 640, 600], [540, 620, 740], [680, 640, 540]) : vowel([460, 520, 500], [420, 480, 610], [600, 560, 440]), f2 = shut ? path(1000, 1050, 950) : wide ? vowel([1250, 1420, 1400], [1200, 1300, 1420], [1500, 1450, 1250]) : vowel([1200, 1400, 1380], [1150, 1250, 1380], [1450, 1400, 1200]);
  const say = (x, late) => t.talk ? Math.sin(x * 19 - late) : 0;                     // a jaw that keeps opening and closing: wah-wah
  ring((x) => f1(x) * (1 + .06 * jaw(x) + .32 * say(x, 0)), shut ? 130 : 58); ring((x) => f2(x) * (1 + .05 * tongue(x) + .24 * say(x, .5)), 80); ring((x) => (wide ? 2700 : 2550) * size * (1 + .03 * jaw(x)), 230); ring((x) => 3700 * size * (1 + .02 * tongue(x)), 260); ring(() => 5300 * size, 480);

  // a small body radiates no bass; lips held shut only let a hum through
  const highpass = (fc) => { const w = Math.tan(Math.PI * fc / sr), k = 1 / (1 + 1.414 * w + w * w), b1 = 2 * (w * w - 1) * k, b2 = (1 - 1.414 * w + w * w) * k; let x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let i = 0; i < n; i++) { const v = out[i], y = k * (v - 2 * x1 + x2) - b1 * y1 - b2 * y2; x2 = x1; x1 = v; y2 = y1; y1 = y; out[i] = y; } };
  highpass(shut ? 110 : 300); if (shut) { const a = 1 - Math.exp(-TAU * 700 / sr); let y = 0; for (let i = 0; i < n; i++) out[i] = y += a * (out[i] - y); }
  else { let p = 0; for (let i = 0; i < n; i++) { const v = out[i]; out[i] = v - .88 * p; p = v; } }

  { let p = 0; for (let i = 0; i < nd; i++) p += out[i] * out[i]; p = Math.sqrt(p / nd) * 2.2; for (let i = 0; i < n; i++) out[i] += extra[i] * p; }
  if (!shut) { let p = 0, h = 0; for (let i = 0; i < nd; i++) p += out[i] * out[i]; p = Math.sqrt(p / nd); const a = 1 - Math.exp(-TAU * 4200 / sr); for (let i = 0; i < n; i++) { const w = rnd() * 2 - 1; h += a * (w - h); out[i] += (w - h) * p * .6 * Math.min(2, air[i] + .3 * force(i / sr)); } }      // spit and breath at the lips
  // a few early echoes, enough to be somewhere
  const dry = out.slice(); for (const [ms, g] of [[11, .1], [19, .08], [31, .06], [47, .045], [71, .03]]) { const L = Math.floor(ms / 1000 * sr); let y = 0; for (let i = L; i < n; i++) { y += .35 * (dry[i - L] - y); out[i] += y * g; } }
  let sq = 0, m = 1e-6; for (let i = 0; i < nd; i++) sq += out[i] * out[i]; const r = Math.sqrt(sq / nd) || 1; for (let i = 0; i < n; i++) { out[i] = Math.tanh(out[i] / r * .24); m = Math.max(m, Math.abs(out[i])); }
  const vol = Math.min(.92, (.36 + .6 * t.push) * (shut ? .45 : wide ? 1.1 : 1)); for (let i = 0; i < n; i++) out[i] = out[i] / m * vol * Math.min(1, (n - i) / 900);
  return out;
}
let audio, gainNode, playing;
function playToot(t, volume) {
  const data = synthToot(t); t.wave = t.wave || data;
  try {
    audio = audio || new (window.AudioContext || window.webkitAudioContext)(); audio.resume(); if (!gainNode) { gainNode = audio.createGain(); gainNode.connect(audio.destination); }
    gainNode.gain.value = volume; if (playing) try { playing.stop(); } catch { /* already over */ }
    const b = audio.createBuffer(1, data.length, 44100); b.copyToChannel(data, 0); playing = audio.createBufferSource(); playing.buffer = b; playing.connect(gainNode); playing.start();
  } catch { /* no audio on this device: the written sound and the wave remain */ }
  return data;
}
if (typeof module !== 'undefined') module.exports = { synthToot };
