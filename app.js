// TOOT LAB — the simulation: meal, trip, toot, explanation.
{
const $ = (s) => document.querySelector(s), calm = matchMedia('(prefers-reduced-motion: reduce)');
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem('toot-lab-' + k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem('toot-lab-' + k, JSON.stringify(v)); } catch { /* private mode */ } } };
const plate = []; let gas = null, stop = 0, last = null, luck = null, found = new Set(store.get('found', []).filter((k) => KINDS[k] || BURPS[k.slice(2)])), timers = [], volume = store.get('volume', .8), muted = false, way = 'toot';
const radio = (n) => $(`[name=${n}]:checked`).value, setRadio = (n, v) => { $(`[name=${n}][value=${v}]`).checked = true; };
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const later = (f, ms) => timers.push(setTimeout(f, ms));
const roll = () => Array.from({ length: 8 }, Math.random);
const FACES = ['calme', 'mange', 'force', 'soulage', 'choc']; FACES.forEach((f) => { new Image().src = `rendus/pip/${f}.webp`; });
const face = (f) => { $('#body').src = `rendus/pip/${f}.webp`; };
const sound = (t) => { const d = playToot(t, muted ? 0 : volume); return d; };

// ---- meal
const AISLES = { All: null, Vegetables: 'beans lentils broccoli cauliflower cabbage asparagus onion garlic mushrooms corn potato sprouts peas sweetpotato artichoke carrot beetroot tofu cucumber tomato bellpepper pumpkin eggplant radish leek kimchi', Fruit: 'apple prunes watermelon mango banana avocado durian pear cherries pineapple strawberries grapes kiwi orange peach blueberries papaya coconut dragonfruit lychee lemon', Meals: 'pizza burger pho ramen dumplings springrolls hummus croissant salmon fries friedchicken shrimp lasagna waffle spaghetti sushi tacos curry concarne falafel hotdog poutine banhmi couscous salad pancakes bread rice oatmeal steak egg chili', 'Dairy and treats': 'milk yogurt cheese icecream soda sparkling kombucha coffee milkshake honey chocolate donut cupcake bubbletea gum popcorn almonds' };
for (const [n, L] of Object.entries(AISLES)) { const b = el('button', { type: 'button', textContent: n }); b.setAttribute('aria-pressed', !L); b.onclick = () => { for (const c of $('#aisles').children) c.setAttribute('aria-pressed', c === b); for (const k in FOODS) $('#food-' + k).hidden = !!L && !L.split(' ').includes(k); }; $('#aisles').append(b); }
for (const [id, f] of Object.entries(FOODS)) {
  const b = el('button', { type: 'button', id: 'food-' + id }, el('img', { src: `rendus/food/${id}.webp`, alt: '', width: 320, height: 320, loading: 'lazy' }), f.name);
  b.setAttribute('aria-pressed', 'false'); b.onclick = () => pick(id); $('#shelf').append(b);
}
function pick(id) {
  const i = plate.indexOf(id);
  if (i >= 0) plate.splice(i, 1); else if (plate.length === 4) { $('#fact').textContent = 'Pip’s plate is full. Tap a chosen food to take it off.'; return; } else plate.push(id);
  $('#fact').textContent = i >= 0 ? `${FOODS[id].name} is off the plate.` : FOODS[id].why; refreshPlate();
}
function refreshPlate() {
  for (const k in FOODS) $('#food-' + k).setAttribute('aria-pressed', plate.includes(k));
  $('#eat').disabled = !plate.length; $('#eat').textContent = plate.length > 1 ? `Eat these ${plate.length} foods` : 'Eat it';
}
$('#surprise').onclick = () => { plate.length = 0; const K = Object.keys(FOODS), n = 2 + Math.floor(Math.random() * 2); while (plate.length < n) { const k = K[Math.floor(Math.random() * K.length)]; if (!plate.includes(k)) plate.push(k); } refreshPlate(); $('#fact').textContent = 'On the menu: ' + plate.map((k) => FOODS[k].name.toLowerCase()).join(', ') + '.'; };
const body = () => ({ lactase: $('#opt-lactase').checked, fast: $('#opt-fast').checked, methane: $('#opt-methane').checked });

function show(id, focus) {
  document.body.classList.toggle('eating', id === 'view-eat'); for (const v of document.querySelectorAll('.view')) v.hidden = v.id !== id;
  if (matchMedia('(max-width:820px)').matches) scrollTo({ top: 0, behavior: 'instant' }); else if (scrollY > 0) $('#lab').scrollIntoView({ behavior: 'instant' });
  if (focus) $(focus).focus({ preventScroll: true });
}

// ---- trip
STOPS.forEach(() => $('#dots').append(el('li')));
$('#eat').onclick = () => { gas = digest(plate, body()); stop = 0; show('view-trip', '#stop-name'); drawStop(); };
$('#next').onclick = () => { if (++stop < STOPS.length) drawStop(); else arrive(); };
$('#back').onclick = () => { if (stop > 0) { stop--; drawStop(); } else $('#again').click(); };
$('#skip').onclick = () => { stop = STOPS.length; arrive(); };
function drawStop() {
  const s = STOPS[stop], b = body(); timers.forEach(clearTimeout); timers = [];
  $('#stop-name').textContent = s.name; $('#stop-time').textContent = s.time; $('#stop-text').textContent = s.text; $('#stop-now').textContent = s.now(gas, b); $('#next').textContent = stop === STOPS.length - 1 ? 'To the controls' : 'Next stop'; $('#back').textContent = stop ? 'Back' : 'Change the meal';
  $('#zoom').src = `rendus/zoom/${s.zoom || s.id}.webp`; $('#team').replaceChildren(...s.team.map(([a, c]) => el('li', {}, el('b', { textContent: a }), ' ' + c))); $('#rumble').hidden = !s.rumble; if (STOPS[stop + 1]) new Image().src = `rendus/zoom/${STOPS[stop + 1].zoom || STOPS[stop + 1].id}.webp`;
  const M = mealAt(gas, s.id), any = M.some((m) => m.grams); $('#meal').hidden = !any;
  $('#meal-bars').replaceChildren(...M.filter((m) => m.grams).map((m) => { const say = [['whole', 'whole'], ['cut', 'cut up'], ['body', 'taken in'], ['bugs', 'eaten by bacteria']].map(([k, w]) => [k, w, Math.round(m[k] * 100)]).filter((x) => x[2]); return el('div', {}, el('span', { textContent: m.name }), el('small', { textContent: m.grams + ' g' }), el('span', { className: 'bar' }, ...say.map(([k, , v]) => { const i = el('i', { className: k }); i.style.width = v + '%'; return i; })), el('span', { className: 'sr', textContent: say.map(([, w, v]) => `${v}% ${w}`).join(', ') })); }));
  [...$('#dots').children].forEach((d, i) => d.classList.toggle('on', i <= stop)); $('#clock').hidden = false; $('#clock').textContent = `Stop ${stop + 1} of ${STOPS.length}, ${s.clock(gas)}`;
  if (matchMedia('(max-width:820px)').matches) scrollTo({ top: 0, behavior: 'instant' });
  organ(s.organ); face(s.id === 'teeth' ? 'mange' : 'calme'); travel(s.path);
  if (s.burp && s.burp(gas)) later(() => { const l = roll(), t = makeBurp(gas, { ...burpResponse(gas, l), move: 'steady' }, 'open', l); gas.upLeft -= t.ml; perform(t); collect(t); }, 1500);
}
$('#rumble').onclick = () => { sound({ move: 'wobble', push: .2, tight: .2, pitch: 30, bursts: 3, rough: .5, water: .8, seat: 'bath', dur: 2.2 + Math.random(), seed: Math.floor(Math.random() * 1e9) }); word('grrrowwwl', 2.6); };
function organ(id) { const o = $('#organ'); o.hidden = !id; if (id) o.src = `rendus/organs/${id}.webp`; $('#pip').classList.toggle('focus', !!id); }
function arrive() { timers.forEach(clearTimeout); timers = []; organ(null); face('force'); $('#clock').hidden = true; travel('rectum', true); $('#result').hidden = $('#see').hidden = true; setRadio('way', 'toot'); setWay(); show('view-toot', '#toot-title'); later(() => face('calme'), 1400); }

// ---- controls
function setWay() {
  way = radio('way'); const b = way === 'burp'; $('#mouths').hidden = !b; $('#seats').hidden = b; $('#tight-name').textContent = b ? 'Throat muscle' : 'Exit muscle'; $('#toot').textContent = b ? 'Burp!' : 'Let it out';
  $('#result').hidden = $('#see').hidden = true; luck = roll(); tank(); auto(); seated();
}
for (const r of document.querySelectorAll('[name=way]')) r.onchange = setWay;
function tank() {
  const b = way === 'burp', left = b ? gas.upLeft : gas.left, done = left < (b ? 8 : 12); $('#tank-text').textContent = done ? (b ? 'The stomach has no spare gas left.' : 'All gone. Pip feels light.') : `${Math.round(left)} ml of gas ${b ? 'in the stomach' : 'waiting'}`; $('#tank-bar').style.width = Math.min(100, left / Math.max(b ? gas.up : gas.gas, 1) * 100) + '%';
  $('#toot').disabled = done; $('#toot-title').textContent = done ? 'Empty!' : left > (b ? 170 : 250) ? 'Pressure is high!' : b ? 'Ready to burp' : 'Ready to toot';
}
function auto() { if (!$('#auto').checked || !gas) return; const r = way === 'burp' ? burpResponse(gas, luck) : bodyResponse(gas, luck); setRadio('move', autoMove(luck[5])); $('#tight').value = r.tight * 100; $('#push').value = r.push * 100; }
$('#auto').onchange = auto; for (const id of ['tight', 'push']) $('#' + id).oninput = () => { $('#auto').checked = false; };
for (const r of document.querySelectorAll('[name=move]')) r.onchange = () => { $('#auto').checked = false; };
const seat = () => radio('seat');
function seated() { const s = seat(), i = $('#seat'); i.hidden = s === 'standing'; if (s !== 'standing') i.src = `rendus/scene/${s}.webp`; }
for (const r of document.querySelectorAll('[name=seat]')) r.onchange = seated;
$('#again').onclick = () => { timers.forEach(clearTimeout); timers = []; gas = null; travel(null); face('calme'); $('#pip').className = ''; $('#plant').src = 'rendus/scene/plant-fresh.webp'; show('view-eat', '#view-eat h2'); };

// ---- toot
$('#toot').onclick = () => {
  if (!gas) return; timers.forEach(clearTimeout); timers = [];
  const set = { tight: $('#tight').value / 100, push: $('#push').value / 100, move: radio('move') }, t = last = way === 'burp' ? makeBurp(gas, set, radio('mouth'), luck) : makeToot(gas, set, seat(), luck); t.gas = gas;
  if (t.burp) gas.upLeft -= t.ml; else gas.left -= t.ml; perform(t); report(t); tank(); luck = roll(); auto();
};
$('#see').onclick = () => { const r = $('#result'), m = matchMedia('(max-width:820px)').matches ? $('#stage').offsetHeight : 0; scrollTo({ top: r.getBoundingClientRect().top + scrollY - m, behavior: calm.matches ? 'instant' : 'smooth' }); $('#kind').tabIndex = -1; $('#kind').focus({ preventScroll: true }); };
$('#replay').onclick = () => last && perform(last);
function perform(t) {
  const ms = t.dur * 1000; sound(t); face(t.burp ? (t.mouth === 'closed' ? 'calme' : t.mouth === 'wide' ? 'soulage' : 'mange') : t.silent ? 'calme' : 'force'); $('#pip').className = t.silent || !organIsOff() ? $('#pip').className : t.push > .6 ? 'go' : 'strain'; word(kindOf(t).word, Math.max(1.3, t.dur + .4)); puffs(t);
  if (navigator.vibrate && !t.silent) try { navigator.vibrate(t.bursts > 1 ? Array.from({ length: t.bursts * 2 - 1 }, (_, i) => i % 2 ? 40 : ms / t.bursts - 40) : ms); } catch { /* not allowed */ }
  later(() => { $('#pip').classList.remove('go', 'strain'); face(t.smell >= 6.5 ? 'choc' : 'soulage'); if (t.smell >= 6) $('#plant').src = 'rendus/scene/plant-wilted.webp'; }, ms); later(() => face(gas && !t.burp && gas.left < 12 ? 'soulage' : 'calme'), ms + 2600);
}
const kindOf = (t) => (t.burp ? BURPS : KINDS)[t.kind], organIsOff = () => $('#organ').hidden;
function collect(t) { found.add((t.burp ? 'b-' : '') + t.kind); store.set('found', [...found]); collection(); }
function word(w, d) { const e = $('#word'); e.classList.remove('on'); e.textContent = w; e.style.setProperty('--d', d + 's'); void e.offsetWidth; e.classList.add('on'); }
function puffs(t) {
  const box = $('#clouds'); box.textContent = ''; const n = Math.round(3 + t.ml / 14), W = $('#stage').clientWidth, p = $('#pip'), size = W * (.07 + t.ml / 1300);
  for (let i = 0; i < n; i++) {
    const side = i % 3 === 0 ? -1 : 1, up = t.burp, im = el('img', { src: `rendus/scene/puff${t.smell >= 4 && i % 4 ? '-smelly' : ''}.webp`, alt: '' }), z = size * (.6 + Math.random() * .8);
    im.style.cssText = `width:${z}px;left:${p.offsetLeft + side * p.offsetWidth * (up ? .03 : .2)}px;top:${p.offsetTop + p.offsetHeight * (up ? .285 : .84)}px;--x:${side * W * (.1 + Math.random() * .3)}px;--y:${-W * (Math.random() * .2 - .03)}px;--d:${1.8 + Math.random() * 1.4}s;animation-delay:${i / n * t.dur}s`; box.append(im);
  }
}
function report(t) {
  const g = t.gas, k = kindOf(t); $('#result').hidden = $('#see').hidden = false; $('#kind').textContent = k.name; const why = t.burp ? explainBurp(t, g) : explain(t, g), parts = t.burp ? g.upParts : g.parts, all = t.burp ? g.up : g.gas;
  $('#announce').textContent = `${k.name}. ${why.map((r) => `${r[0]}: ${r[1]}`).join('. ')}.`;
  $('#why').replaceChildren(...why.map(([a, b, v, c]) => { const i = el('i'); i.style.width = Math.max(2, v * 100) + '%'; return el('div', {}, el('dt', {}, el('span', { textContent: a }), el('span', { textContent: b })), el('dd', {}, el('span', { className: 'bar' }, i), c)); }));
  const C = { Nitrogen: '#5b8df6', Hydrogen: '#d8331a', 'Carbon dioxide': '#e0679a', Methane: '#8f9a22', Oxygen: '#1f3f9e' }, P = Object.entries(parts).filter((p) => p[1] / all > .004).sort((a, b) => b[1] - a[1]);
  $('#mix').replaceChildren(...P.map(([n, v]) => { const i = el('i'), q = v / all * 100; i.style.cssText = `width:${q}%;--c:${C[n]}`; return el('div', {}, el('span', { textContent: n }), el('span', { className: 'bar' }, i), el('b', { textContent: q < 1 ? '<1%' : Math.round(q) + '%' })); }), el('p', { textContent: t.burp ? 'A burp is swallowed air, plus carbon dioxide from fizzy drinks. No bacteria needed.' : 'Nitrogen and oxygen are swallowed air. The rest is mostly made by bacteria. Sulphur gases are far too small a share to draw.' }));
  $('#foods').replaceChildren(...g.ids.map((i) => el('li', {}, el('img', { src: `rendus/food/${i}.webp`, alt: '' }), el('span', { textContent: FOODS[i].why }))));
  collect(t); drawWave(t.wave);
}
function drawWave(d) {
  const c = $('#wave'), r = devicePixelRatio || 1, w = c.width = c.clientWidth * r, h = c.height = c.clientHeight * r, x = c.getContext('2d'); x.fillStyle = getComputedStyle(c).color; const n = Math.floor(w / (4 * r));
  let top = .02; const P = Array.from({ length: n }, (_, i) => { let m = 0; for (let j = Math.floor(i / n * d.length); j < (i + 1) / n * d.length; j++) m = Math.max(m, Math.abs(d[j])); top = Math.max(top, m); return m; });
  P.forEach((m, i) => { const H = Math.max(2 * r, m / Math.max(top, .25) * h * .84); x.fillRect(i * 4 * r, (h - H) / 2, 2.6 * r, H); });
}
addEventListener('resize', () => { if (last && last.wave && !$('#result').hidden) drawWave(last.wave); });
function collection() { const K = [...Object.entries(KINDS), ...Object.entries(BURPS).map(([k, v]) => ['b-' + k, v])]; $('#found summary').textContent = `Sounds discovered: ${found.size} of ${K.length}`; $('#kinds').replaceChildren(...K.map(([k, v]) => el('li', { className: found.has(k) ? '' : 'no', textContent: found.has(k) ? v.name : k.startsWith('b-') ? 'A burp to find' : 'A toot to find' }))); }

// ---- food and gas travelling through the window
const cv = $('#food'), cx = cv.getContext('2d'); let route = null, t0 = 0, resting = false, raf = 0;
PATHS.duodenum = [...PATHS.stomach.slice(-6), ...PATHS.small.slice(0, 7)];
const pics = {}; const pic = (k) => pics[k] || (pics[k] = Object.assign(new Image(), { src: `rendus/food/${k}.webp`, onload: () => paint() }));
function travel(path, still) { route = path; resting = !!still; t0 = performance.now(); if (path === 'mouth') plate.forEach(pic); cancelAnimationFrame(raf); if (calm.matches || !path) paint(); else raf = requestAnimationFrame(loop); }
function loop() { paint(); if (route && !document.hidden) raf = requestAnimationFrame(loop); }
document.addEventListener('visibilitychange', () => { if (!document.hidden && route && !calm.matches) { cancelAnimationFrame(raf); raf = requestAnimationFrame(loop); } });
const at = (P, u) => { const f = Math.max(0, Math.min(1, u)) * (P.length - 1), i = Math.min(P.length - 2, Math.floor(f)), k = f - i; return [P[i][0] + (P[i + 1][0] - P[i][0]) * k, P[i][1] + (P[i + 1][1] - P[i][1]) * k]; };
function dot(x, y, r, c, ring) { cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.fillStyle = c; cx.fill(); if (ring) { cx.lineWidth = Math.max(1, r * .22); cx.strokeStyle = ring; cx.stroke(); } }
function bubbles(P, amount, time, w, h) { const n = Math.min(34, Math.round(amount / 11)); for (let i = 0; i < n; i++) { const u = (i + .5) / n, [x, y] = at(P, u + Math.sin(time * .7 + i * 2.1) * .012), r = w * (.007 + .0055 * ((i * 7) % 5) / 4) * (1 + .15 * Math.sin(time * 2 + i)); dot(x * w + Math.sin(i * 9) * w * .012, y * h + Math.cos(i * 5) * h * .008, r, '#f6ffb0d0', '#6b7a12'); } }
function paint() {
  const r = Math.min(2, devicePixelRatio || 1), W = Math.round(cv.clientWidth * r), H = Math.round(cv.clientHeight * r); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; } cx.clearRect(0, 0, W, H); if (!route || !gas) return;
  const s = calm.matches ? 1.6 : (performance.now() - t0) / 1000, time = calm.matches ? 0 : performance.now() / 1000, P = PATHS[route];
  if (route === 'mouth') { plate.forEach((k, i) => { const u = (s - i * .55) / .9; if (!calm.matches && (u < 0 || u > 1)) return; const v = calm.matches ? 0 : u, im = pic(k), z = W * .24 * (1 - v * .6); if (im.complete && im.naturalWidth) cx.drawImage(im, W * ((.08 + (calm.matches ? i * .22 : 0)) * (1 - v) + .5 * v) - z / 2 + (calm.matches ? W * .1 : 0), H * (.4 * (1 - v) + .285 * v - Math.sin(v * Math.PI) * .12) - z / 2, z, z); }); return; }
  if (route === 'colon' || route === 'rectum') bubbles(PATHS.colon, gas.left, time, W, H);
  if (route === 'rectum' || route === 'stomach') bubbles(PATHS.stomach, gas.upLeft * .7, time, W, H);
  if (resting) return;
  const n = route === 'oesophagus' ? 4 : 9, col = { oesophagus: '#8c3b1c', stomach: '#ffd98a', duodenum: '#e8d25a', small: '#ffe39a', colon: '#7a4320', rectum: '#7a4320' }[route];
  for (let i = 0; i < n; i++) { const lead = Math.min(1, s / 2.2), u = route === 'oesophagus' ? (s * .6 + i * .07) % 1.15 : Math.max(0, lead - i * (route === 'stomach' ? .11 : .055)); if (u > 1) continue; const [x, y] = at(P, u), wob = Math.sin(time * 5 + i * 1.7); dot(x * W + (route === 'stomach' ? wob * W * .02 : 0), y * H + (route === 'stomach' ? Math.cos(time * 4 + i) * H * .012 : 0), W * (route === 'stomach' ? .017 : .013) * (1 + .12 * wob), col, '#3a1510'); }
}
addEventListener('resize', paint);

// ---- learning sections
const base = { dur: .95, bursts: 1, water: 0, push: .62, tight: .35, pitch: 92, seat: 'standing' };
const PAIRS = [
  ['balloon', 'Tight or loose?', 'Stretch a balloon’s neck and it squeals. Let it hang loose and it flaps slowly. The exit muscle does the same.', ['Loose', { tight: .08, pitch: 42 }], ['Tight', { tight: .9, pitch: 370 }]],
  ['trumpet', 'Gentle or strong?', 'A trumpet player blows harder to play louder. More gas pressure shakes the opening more.', ['Gentle', { push: .12, dur: 1.2, pitch: 82 }], ['Strong', { push: 1, pitch: 104 }]],
  ['prunes', 'Dry or wet?', 'Sorbitol, undigested lactose and chilli can leave more water in the gut. Gas bubbling through it sounds broken up.', ['Dry', {}], ['Wet', { water: .9, tight: .2, pitch: 88 }]],
  ['whistle', 'Steady or sliding?', 'If the muscle moves while the gas is leaving, the note moves too, like a slide whistle.', ['Lets go', { move: 'loosen', dur: 1.3, pitch: 150, tight: .5 }], ['Closes up', { move: 'tighten', dur: 1.2, pitch: 140, tight: .5 }]],
  ['popcorn', 'Even or ragged?', 'When both sides of the opening flap in step, you get a note. When they flap out of step, like popcorn, you get a tear.', ['Even', { rough: 0, pitch: 130, dur: 1.1 }], ['Ragged', { rough: 1, pitch: 95, push: .85, dur: 1.1 }]],
  ['sparkling', 'Burp: mouth closed or open?', 'A burp flutters at the top of the food pipe. Your throat and mouth then shape it, just as they shape your voice.', ['Closed', { burp: true, mouth: 'closed', pitch: 50, water: .16, tight: .3, push: .7 }], ['Wide open', { burp: true, mouth: 'wide', pitch: 50, water: .16, tight: .3, push: .9 }]],
  ['bath', 'In air or under water?', 'Under water the buzz is swallowed. You hear bubbles ringing instead: big ones low, small ones high.', ['Air', { dur: 1.3 }], ['Bath', { seat: 'bath', dur: 1.3 }]],
  ['cushion', 'Soft or hard seat?', 'Foam swallows high frequencies. Wood vibrates along and makes everyone turn around.', ['Cushion', { seat: 'cushion' }], ['Bench', { seat: 'chair' }]],
];
$('#pairs').append(...PAIRS.map(([img, h, p, ...ab]) => el('div', { className: 'pair' }, el('img', { src: `rendus/${FOODS[img] ? 'food' : 'scene'}/${img}.webp`, alt: '', loading: 'lazy' }), el('div', {}, el('h3', { textContent: h }), el('p', { textContent: p }), el('div', {}, ...ab.map(([n, o]) => { const b = el('button', { type: 'button', textContent: n }); b.setAttribute('aria-label', `Hear it: ${n.toLowerCase()}`); b.onclick = () => sound({ ...base, ...o, seed: 4242 }); return b; }))))));
$('#tour').append(...STOPS.map((s) => el('li', {}, el('img', { src: `rendus/zoom/${s.zoom || s.id}.webp`, alt: '', loading: 'lazy', width: 480, height: 480 }), el('div', {}, el('h3', { textContent: s.name }), el('b', { textContent: s.time }), el('p', { textContent: s.text })))));

// ---- volume
const setVol = () => { $('#vol').value = volume * 100; $('#mute').textContent = muted || !volume ? 'Sound off' : 'Sound on'; $('#mute').setAttribute('aria-pressed', muted); if (gainNode) gainNode.gain.value = muted ? 0 : volume; };
$('#vol').oninput = (e) => { volume = e.target.value / 100; muted = false; store.set('volume', volume); setVol(); }; $('#mute').onclick = () => { muted = !muted; setVol(); };
document.body.classList.add('eating'); setVol(); refreshPlate(); collection();
}
