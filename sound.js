// TOOT LAB — every sound is computed, nothing is recorded.
// Gas pressure pushes the opening apart, the muscle snaps it shut, again and again. Each opening lets out a puff of air:
// puffs per second = pitch, size of each puff = loudness. The puffs then go through a few body resonances.
function synthToot(t, sr = 44100) {
  let s = (t.seed || 1) >>> 0; const rnd = () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296);
  const n = Math.floor(sr * (t.dur + .18)), out = new Float32Array(n), nd = t.dur * sr;
  // separate pockets of gas
  const cuts = []; let acc = 0; for (let i = 0; i < t.bursts; i++) { acc += .6 + rnd() * .8; cuts.push(acc); }
  const pockets = cuts.map((c, i) => [(i ? cuts[i - 1] : 0) / acc, c / acc, 1 + (rnd() - .5) * .22]);
  const main = t.move === 'encore' ? 1 - Math.min(.45, .62 / t.dur) : 1, ts = t.dur;                      // encore: a main part, a pause, a little extra
  let phase = 0, cyc = 1, odd = 1, skip = 1, open = .45, wander = 0, wanderTo = 0, prev = 0, bub = 0, bubF = 0, bubP = 0, lpN = 0, ki = 0;
  for (let i = 0; i < nd; i++) {
    const x = i / nd, extra = x > main, gapE = main < 1 ? (x - main) * ts : 0, k = pockets[ki < pockets.length - 1 && x >= pockets[ki][1] ? ++ki : ki], u = (x - k[0]) / (k[1] - k[0]), len = (k[1] - k[0]) * t.dur;
    const gap = t.bursts > 1 ? Math.min(.05, len * .25) / len : 0;
    let P = Math.min(1, u * len / .018) * Math.min(1, Math.max(0, 1 - gap - u) * len / .045);           // rise and release
    P *= (1 - .45 * x) * (1 + .18 * wander);
    if (main < 1) P = extra ? (gapE < .3 ? 0 : .75 * Math.min(1, (gapE - .3) / .012) * Math.min(1, Math.max(0, (1 - x) * ts / .05))) : P * Math.min(1, (main - x) * ts / .05);
    if (t.silent) { const w = rnd() * 2 - 1; lpN += .22 * (w - lpN); out[i] = lpN * Math.sin(Math.PI * Math.min(1, x * 1.02)) * .5; if (i % 900 === 0) wanderTo = rnd() * 2 - 1; wander += .0006 * (wanderTo - wander); continue; }
    if (i % 1800 === 0) wanderTo = rnd() * 2 - 1; wander += .0009 * (wanderTo - wander);
    const m = t.move, end = m === 'loosen' ? 1.45 - .95 * x : m === 'tighten' ? .7 + 1.5 * x * x * x + .3 * x : m === 'wobble' ? 1 + .3 * Math.sin(x * ts * 2 * Math.PI * (t.burp ? 4.2 : 3.4)) : m === 'encore' ? (extra ? 1.5 : 1 - .1 * x) : t.tight > .6 ? 1 + .35 * x * x : 1 - .3 * x * x;                                           // a tight one ends in a squeak, a loose one sags
    phase += t.pitch * k[2] * end * (.8 + .25 * P) * (1 + .13 * wander) * cyc / sr;
    if (phase >= 1) { phase -= 1; cyc = 1 + (rnd() - .5) * (.1 + .5 * t.water + .12 * (1 - t.tight)); odd = -odd; if (t.burp) cyc *= 1 + .07 * odd; skip = rnd() < .03 + .3 * t.water ? .15 + .3 * rnd() : .8 + .3 * rnd(); open = .34 + .2 * (1 - t.tight) + .08 * rnd();
      if (t.water > .3 && rnd() < t.water * .3) { bub = .9; bubF = 260 + 620 * rnd(); bubP = 0; } }
    const a = phase < open ? Math.pow(Math.sin(Math.PI * phase / open), 1.4) * skip * (t.burp ? 1 + .22 * odd : 1) * P : 0;              // opening
    const puff = (a - prev) * sr / (t.pitch * 9); prev = a;                                                // what reaches the ear is the change in flow
    bubF *= 1.00004; bubP += bubF / sr; bub *= 1 - 26 / sr;
    out[i] = puff * .8 + a * .35 + (rnd() * 2 - 1) * a * (.1 + .16 * t.push) + Math.sin(bubP * 2 * Math.PI) * bub * .5 * t.water * P;
  }
  // body, then seat
  const bq = (type, f, q, g) => { const w = 2 * Math.PI * f / sr, c = Math.cos(w), al = Math.sin(w) / (2 * q); let b0, b1, b2; const a0 = 1 + al; if (type === 'lp') { b0 = b2 = (1 - c) / 2; b1 = 1 - c; } else if (type === 'hp') { b0 = b2 = (1 + c) / 2; b1 = -(1 + c); } else { b0 = al; b1 = 0; b2 = -al; } const y = new Float32Array(n); let x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let i = 0; i < n; i++) { const x = out[i], v = (b0 * x + b1 * x1 + b2 * x2 + 2 * c * y1 - (1 - al) * y2) / a0; x2 = x1; x1 = x; y2 = y1; y1 = v; y[i] = v * g; } return y; };
  const mix = (d, L) => { for (let i = 0; i < n; i++) { let v = out[i] * d; for (const l of L) v += l[i]; out[i] = v; } };
  if (t.burp) {                                                    // throat and mouth: the vowel slides from “uh” to “oo” as the mouth closes
    const V = { closed: [[230, 3, 1.6], [900, 5, .06]], open: [[560, 4, 1.5], [950, 5, 1], [2400, 6, .3]], wide: [[760, 4, 1.5], [1250, 5, 1.2], [2650, 6, .6]] }[t.mouth || 'open'], W = t.mouth === 'closed' ? V : [[360, 4, 1.7], [720, 5, .8], [2200, 6, .12]];
    const A = V.map((p) => bq('bp', ...p)), B = W.map((p) => bq('bp', ...p)), breath = t.silent ? .5 : .08;
    for (let i = 0; i < n; i++) { const x = Math.min(1, i / nd), k = x < .55 ? 0 : (x - .55) / .45; let a = 0, b = 0; for (const l of A) a += l[i]; for (const l of B) b += l[i]; out[i] = out[i] * breath * (t.mouth === 'closed' ? .3 : 1) + a * (1 - k) + b * k; }
  }
  else mix(.35, [bq('bp', 210, 1.6, .9), bq('bp', 560, 2, .8), bq('bp', 1350, 2.2, .5)]);
  if (t.seat === 'cushion') out.set(bq('lp', 420, .8, 1));
  if (t.seat === 'chair') mix(.8, [bq('bp', 245, 9, 1.8), bq('bp', 610, 10, 1.2)]);
  out.set(bq('lp', 6500, .7, 1)); out.set(bq('hp', 38, .7, 1));
  let m = 1e-6; for (let i = 0; i < n; i++) m = Math.max(m, Math.abs(out[i]));
  const g = (t.silent ? .16 : .3 + .6 * t.push) * (t.seat === 'cushion' ? .55 : 1) * ({ closed: .4, wide: 1.15 }[t.mouth] || 1) / m; for (let i = 0; i < n; i++) out[i] = Math.tanh(out[i] * g * 1.25) * .8;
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
