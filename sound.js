// TOOT LAB — every sound is computed, nothing is recorded.
// Real toots and burps are not steady notes: they are trains of small, uneven explosions. Pressure builds behind closed
// muscle, forces it open, escapes, and the muscle slaps shut. The longer it stayed shut, the bigger the next puff.
// 1. lay out the puffs one by one  2. draw the air flow, hiss and skin slap of each  3. body or throat resonances that move  4. a tiled room
function synthToot(t, sr = 44100) {
  if (t.burp && !t.silent) return synthBurp(t, sr);
  let s = (t.seed || 1) >>> 0; const rnd = () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296), gauss = () => (rnd() + rnd() + rnd() + rnd() - 2) * 1.7;
  const D = t.dur, nd = Math.floor(D * sr), n = nd + Math.floor(.42 * sr), TAU = 2 * Math.PI, clip = (x, a, b) => Math.max(a, Math.min(b, x));
  let out = new Float32Array(n); const exc = new Float32Array(n);
  const drift = (rate) => { const G = Array.from({ length: Math.ceil((D + .6) * rate) + 4 }, gauss); return (x) => { const p = Math.max(0, x) * rate, i = Math.floor(p), f = p - i, k = f * f * (3 - 2 * f); return (G[i] || 0) * (1 - k) + (G[i + 1] || 0) * k; }; };
  const slow = drift(3), mid = drift(9), fast = drift(24), rough = drift(4.5), body = drift(2.5), swell = drift(7);

  // pockets of gas, separated by short closures
  const pockets = []; if (t.move === 'encore') { const a = Math.max(D * .5, D - .62); pockets.push([0, a, 1, 1], [a + .24 + rnd() * .08, D, 1.35 + rnd() * .3, .7]); }
  else { let c = 0; const w = Array.from({ length: t.bursts }, () => .45 + rnd()), W = w.reduce((a, b) => a + b, 0); w.forEach((v, i) => { const L = v / W * D, gap = i < t.bursts - 1 ? Math.min(L * .4, .025 + rnd() * .07) : 0; pockets.push([c, c + L - gap, 1 + gauss() * .09, .75 + rnd() * .35]); c += L; }); }
  const pocketAt = (x) => pockets.find((p) => x >= p[0] && x < p[1]);
  const attack = .008 + .03 * (1 - t.push), release = t.tight > .6 ? .035 : .09;
  const pressure = (x) => { const p = pocketAt(x); if (!p) return 0; const a = x - p[0], b = p[1] - x; return p[3] * Math.min(1, a / attack) * Math.min(1, b / Math.min(release, (p[1] - p[0]) * .5)) * (1 - .4 * x / D) * clip(1 + .22 * swell(x) + .1 * fast(x), .3, 1.5); };
  const curve = (x) => { const u = x / D; switch (t.move) { case 'loosen': return 1.5 - 1.0 * Math.pow(u, .8); case 'tighten': return .72 + .3 * u + 1.35 * u * u * u; case 'wobble': return 1 + .27 * Math.sin(x * TAU * 3.8) * (1 + .3 * mid(x)); default: return t.tight > .62 ? 1 + .3 * u * u : 1.06 - .16 * u; } };

  const V = n; let lp = 0;
  if (t.silent) {                                                  // no flutter: only breathy, uneven hiss and a few faint ticks
    for (let i = 0; i < nd; i++) { const x = i / sr, u = x / D, e = Math.sin(Math.PI * Math.min(1, u * 1.04)) * clip(.75 + .3 * swell(x) + .2 * fast(x), .1, 1.4); lp += .5 * ((rnd() * 2 - 1) - lp); exc[i] = lp * e; }
    for (let k = 0; k < 5; k++) { const i0 = Math.floor(rnd() * nd * .9), L = 90; for (let i = 0; i < L; i++) exc[i0 + i] += (rnd() * 2 - 1) * Math.exp(-i / 18) * .7; }
  } else {
    let x = 0, odd = 1;
    while (x < D) {
      const P = pressure(x), p = pocketAt(x); if (!p || P < .03) { x += .003; continue; }
      const left = (D - x) / D, sputter = t.tight > .6 ? 0 : clip(1 - left / .3, 0, 1);                     // running out of gas
      const wild = clip(.2 + .32 * rough(x) + .25 * t.water - .3 * t.tight + .4 * sputter, 0, 1);  // calm buzz ↔ ragged rattle
      const f = clip(t.pitch * p[2] * curve(x) * (.76 + .34 * Math.min(1.2, P)) * (.72 + .28 * Math.min(1, (x - p[0]) / .035)) * (1 + .085 * slow(x) + .05 * mid(x) + .02 * fast(x)) * (1 - .5 * sputter * sputter), 16, 900), T0 = 1 / f;
      odd = -odd; let T = T0 * (1 + odd * .3 * wild + gauss() * (.018 + .085 * wild)); if (rnd() < .008 + .1 * wild * wild + .1 * t.water + .22 * sputter) T *= 1.5 + rnd();
      T = Math.max(T, T0 * .45); x += T; if (x >= D) break;
      const A = Math.min(1.6, pressure(x)) * Math.pow(T / T0, .85) * (1 + gauss() * (.06 + .16 * wild)); if (A <= .02) continue;
      const To = Math.min(T * (.4 + .22 * (1 - t.tight)), .0036) * (.85 + .3 * rnd()), rise = To * .7, fall = To - rise, i0 = Math.max(0, Math.ceil((x - To) * sr)), i1 = Math.min(n - 1, Math.floor(x * sr)), norm = Math.sqrt(.0025 / To), hiss = .16 + .22 * t.push * wild + .15 * t.water; let h = 0;
      for (let i = i0; i <= i1; i++) {
        const q = i / sr - (x - To), up = q < rise, flow = up ? .5 - .5 * Math.cos(Math.PI * q / rise) : Math.cos(Math.PI / 2 * (q - rise) / fall), d = up ? .5 * Math.PI / rise * Math.sin(Math.PI * q / rise) : -Math.PI / 2 / fall * Math.sin(Math.PI / 2 * (q - rise) / fall);
        const w = rnd() * 2 - 1; h += .6 * (w - h); exc[i] += A * norm * (d * .0011 + (w - h * .5) * flow * flow * hiss);
      }
      const slap = Math.floor(sr * (.0012 + .002 * t.water)), g = A * (.1 + .38 * t.water + .14 * wild);          // skin meeting skin
      for (let i = 0; i < slap * 3 && i1 + i < n; i++) exc[i1 + i] += (rnd() * 2 - 1) * Math.exp(-i / slap) * g;
      if (rnd() < t.water * .3) { const b = 320 + 900 * rnd(), L = Math.floor(sr * (.008 + .016 * rnd())), z = A * t.water * (.35 + .4 * rnd()); let ph = 0; for (let i = 0; i < L * 3 && i1 + i < n; i++) { ph += b * (1 + .55 * i / L) / sr; out[i1 + i] += Math.sin(ph * TAU) * Math.exp(-i / L) * Math.min(1, i / 30) * z * .5; } }  // bubble bursting
    }
  }

  // resonances, drifting because soft tissue never holds still
  const res = (F, q, gain) => { let a = 0, b = 0, g = 0, k = 1 / q, d = 1; for (let i = 0; i < V; i++) { if (i % 48 === 0) { g = Math.tan(Math.PI * clip(F(i / sr), 60, 9000) / sr); d = 1 / (1 + g * (g + k)); } const v3 = exc[i] - b, v1 = d * (a + g * v3), v2 = b + g * v1; a = 2 * v1 - a; b = 2 * v2 - b; out[i] += v1 * k * gain; } };
  const size = .9 + rnd() * .2;
  if (t.silent) { res((x) => 1150 * (1 + .12 * body(x)), 1.4, .8); res((x) => 2900 * (1 + .1 * body(x)), 1.6, .8); res(() => 5200, 1.5, .4); }
  else {
    const k = size * (.86 + .38 * t.tight), m = (f, a) => (x) => f * k * (1 + a * body(x) + .05 * mid(x));
    res(m(185, .06), 1.6, 1.0); res(m(430, .12), 2.6, 1.05); res(m(880, .14), 3.2, .85); res(m(1650, .1), 3.4, .55 + .25 * t.push); res(m(2900, .07), 3.2, .3 + .3 * t.push); res(m(4700, .04), 2.4, .1 + .2 * t.push);
  }
  // close-up brightness: the crackle above 700 Hz is what tells an ear “skin and air”, not “buzzer”
  if (!t.silent) { const a = 1 - Math.exp(-TAU * 700 / sr), b = 1 - Math.exp(-TAU * 2200 / sr), k = 1.7 + .9 * t.push, z = 1.5; let l = 0, h = 0; for (let i = 0; i < n; i++) { const v = out[i]; l += a * (v - l); h += b * (v - h); out[i] = v * .7 + (v - l) * k + (v - h) * z; } }
  // seat
  const one = (fc) => { const a = 1 - Math.exp(-TAU * fc / sr); let y1 = 0, y2 = 0; for (let i = 0; i < n; i++) { y1 += a * (out[i] - y1); y2 += a * (y1 - y2); out[i] = y2; } };
  if (t.seat === 'cushion') one(620);
  if (t.seat === 'chair') { const src = exc.slice(); exc.set(out); res(() => 238, 11, 1.1); res(() => 515, 12, .8); res(() => 1120, 12, .45); exc.set(src); }
  // small tiled room
  const wet = t.seat === 'cushion' ? .05 : t.mouth === 'closed' ? .06 : .15, tail = new Float32Array(n);
  for (const [ms, fb] of [[29.7, .62], [37.1, .6], [41.1, .57], [43.7, .55]]) { const L = Math.floor(ms / 1000 * sr), B = new Float32Array(L); let j = 0, d = 0; for (let i = 0; i < n; i++) { const y = B[j]; d += .45 * (y - d); B[j] = out[i] + d * fb; tail[i] += y; if (++j === L) j = 0; } }
  for (const ms of [5, 1.7]) { const L = Math.floor(ms / 1000 * sr), B = new Float32Array(L); let j = 0; for (let i = 0; i < n; i++) { const y = B[j], v = tail[i] + y * .6; tail[i] = y - v * .6; B[j] = v; if (++j === L) j = 0; } }
  let hp = 0, m = 1e-6; for (let i = 0; i < n; i++) { const v = out[i] + tail[i] * wet; hp += .0055 * (v - hp); out[i] = v - hp; }
  // loudness: level the peaks a little, as an ear or a microphone would
  let sq = 0, c = 0; for (let i = 0; i < nd; i++) if (Math.abs(out[i]) > 1e-4) { sq += out[i] * out[i]; c++; } const r = Math.sqrt(sq / Math.max(1, c)) || 1; for (let i = 0; i < n; i++) { out[i] = Math.tanh(out[i] / r * .42); m = Math.max(m, Math.abs(out[i])); }
  const vol = (t.silent ? .13 : .3 + .6 * t.push) * (t.seat === 'cushion' ? .55 : 1) * ({ closed: .45, wide: 1.1 }[t.mouth] || 1); for (let i = 0; i < n; i++) out[i] = out[i] / m * Math.min(.92, vol) * Math.min(1, (n - i) / 900);
  return out;
}
// Burps have their own voice, matched to measurements of real ones: the throat flaps slowly (about 30 to 80 times a second) and
// very unevenly, each flap is a rough crack of air, and the throat and mouth ring at about 550, 1500, 2600 and 3700 Hz. Almost no bass.
function synthBurp(t, sr = 44100) {
  let s = (t.seed || 1) >>> 0; const rnd = () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296), gauss = () => (rnd() + rnd() + rnd() + rnd() - 2) * 1.7;
  const D = t.dur, nd = Math.floor(D * sr), n = nd + Math.floor(.4 * sr), TAU = 2 * Math.PI, clip = (x, a, b) => Math.max(a, Math.min(b, x));
  const drift = (rate) => { const G = Array.from({ length: Math.ceil((D + .6) * rate) + 4 }, gauss); return (x) => { const p = Math.max(0, x) * rate, i = Math.floor(p), f = p - i, k = f * f * (3 - 2 * f); return G[i] * (1 - k) + G[i + 1] * k; }; };
  const slow = drift(2.5), swell = drift(6), quick = drift(17), tongue = drift(3), jaw = drift(4), shut = t.mouth === 'closed', wide = t.mouth === 'wide';

  // when gas is coming up: one belch, a belch and an afterthought, or a few fizzy waves
  const waves = []; if (t.move === 'encore') { const a = Math.max(D * .5, D - .6); waves.push([0, a, 1], [a + .2 + rnd() * .08, D, .75]); }
  else { let c = 0; for (let i = 0; i < t.bursts; i++) { const L = D / t.bursts * (i === t.bursts - 1 ? 1 : .8 + rnd() * .3), e = i === t.bursts - 1 ? D : c + L; waves.push([c, e - (i < t.bursts - 1 ? .03 + rnd() * .04 : 0), .8 + rnd() * .3]); c = e; } }
  const force = (x) => { const w = waves.find((w) => x >= w[0] && x < w[1]); if (!w) return 0; const a = x - w[0], b = w[1] - x, u = a / (w[1] - w[0]); return w[2] * Math.min(1, .35 + a / .05) * Math.min(1, b / Math.min(.16, (w[1] - w[0]) * .4)) * (1.05 - .35 * u) * clip(1 + .3 * swell(x) + .13 * quick(x), .3, 1.7); };
  const tune = (x) => { const u = x / D; switch (t.move) { case 'loosen': return 1.45 - .8 * u; case 'tighten': return .75 + .85 * u * u; case 'wobble': return 1 + .35 * Math.sin(x * TAU * 4.2); default: return .9 + .25 * Math.sin(Math.PI * Math.min(1, u * 1.2)); } };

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
  let lp = 0; for (let i = 0; i < n; i++) { const w = rnd() * 2 - 1; lp += .75 * (w - lp); src[i] = src[i] * .6 + lp * (air[i] + .1 * force(i / sr)) * 1.25; }

  // throat and mouth, one resonance after the other as in a real voice
  let out = src; const size = .95 + rnd() * .12;
  const ring = (F, bw) => { const y = new Float32Array(n); let y1 = 0, y2 = 0, a = 0, b = 0, c = 0; for (let i = 0; i < n; i++) { if (i % 32 === 0) { const f = clip(F(i / sr), 90, 9000), r = Math.exp(-Math.PI * bw / sr); c = -r * r; b = 2 * r * Math.cos(TAU * f / sr); a = 1 - b - c; } const v = a * out[i] + b * y1 + c * y2; y2 = y1; y1 = y[i] = v; } out = y; };
  const path = (a, m, z) => (x) => { const u = clip(x / D, 0, 1), k = Math.min(1, u / .22), e = clip((u - .65) / .35, 0, 1); return (a + (m - a) * k + (z - m) * e) * size; };
  const f1 = shut ? path(280, 300, 260) : wide ? path(480, 690, 560) : path(420, 570, 430), f2 = shut ? path(1000, 1050, 950) : wide ? path(1350, 1600, 1480) : path(1250, 1480, 1300);
  ring((x) => f1(x) * (1 + .06 * jaw(x)), shut ? 130 : 105); ring((x) => f2(x) * (1 + .05 * tongue(x)), 125); ring((x) => (wide ? 2700 : 2550) * size * (1 + .03 * jaw(x)), 230); ring((x) => 3700 * size * (1 + .02 * tongue(x)), 260); ring(() => 5300 * size, 480);

  // a small body radiates no bass; lips held shut only let a hum through
  const highpass = (fc) => { const w = Math.tan(Math.PI * fc / sr), k = 1 / (1 + 1.414 * w + w * w), b1 = 2 * (w * w - 1) * k, b2 = (1 - 1.414 * w + w * w) * k; let x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let i = 0; i < n; i++) { const v = out[i], y = k * (v - 2 * x1 + x2) - b1 * y1 - b2 * y2; x2 = x1; x1 = v; y2 = y1; y1 = y; out[i] = y; } };
  highpass(shut ? 110 : 300); if (shut) { const a = 1 - Math.exp(-TAU * 700 / sr); let y = 0; for (let i = 0; i < n; i++) out[i] = y += a * (out[i] - y); }
  else { let p = 0; for (let i = 0; i < n; i++) { const v = out[i]; out[i] = v - .88 * p; p = v; } }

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
