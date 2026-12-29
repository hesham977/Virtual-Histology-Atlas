/* Histology atlas: labelled light and electron micrographs, by chapter, with on-demand labels.
   Images, labels and descriptions: Digital Histology (Virginia Commonwealth University; A. S. Pakurar and J. W. Bigbee),
   CC BY-NC-SA 4.0, adapted (resized, labels repacked); plus Michigan SecondLook Histology (M. Hortsch, University of Michigan), CC BY-NC-SA 4.0, adapted. Website-only material (data-histo/): not part of the offline app. */
import { t, lang } from './i18n.js?v=ui58';
import { ar, expand, load as terms } from './terms.js?v=ui58';
import { w } from './words2.js?v=ui58';
import { store } from './store.js?v=ui58';

const $ = (s) => document.querySelector(s);
const DIR = 'data-histo/', VER = 'h24', JV = 'ui58';     // pictures keep their version; texts and names have their own
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
/* names stay hidden until the pointer touches a structure; the choice of the reader is kept and is shared by the four atlases */
const allNames = () => { try { return localStorage.getItem('atlas.names') === 'all'; } catch { return false; } }, keepNames = (on) => { try { localStorage.setItem('atlas.names', on ? 'all' : 'hover'); } catch { /* storage blocked */ } };
const SECS = ['basics', 'cells', 'tissues', 'organs'];
let IDX = null, sTurn = 0;
const say = (k, d) => dispatchEvent(new CustomEvent('atlas:' + k, { detail: d }));   // learn.js adds its parts to the page when it hears these
const CH = {};                                 // loaded chapter files
const S = { ch: null, i: -1, list: null, on: new Set(), all: false, hover: -1, zoom: 1, px: 0, py: 0, quiz: null, score: [0, 0], q: '', mod: '', test: false, rev: new Set(), nh: -1, NM: allNames() };
let cv, g, img = null, spr = null, sprData = null, raf = 0, started = false;

const get = async (f) => { const r = await fetch(`${DIR}${f}?v=${JV}`); if (!r.ok) throw new Error(`${f}: ${r.status}`); return r; };
const chap = async (id) => CH[id] || (CH[id] = await (await get(`${id}.json`)).json());
const loadImg = (src) => new Promise((ok, no) => { const im = new Image(); im.decoding = 'async'; im.onload = () => ok(im); im.onerror = () => no(new Error(src)); im.src = src; });

/* ---------------------------------------------------------------- panel */
function buildNav() {
  const box = $('#hNav'); box.innerHTML = '';
  const hb = document.createElement('button'); hb.dataset.c = ''; hb.className = 'home';
  hb.innerHTML = `<span>${esc(t('h_home'))}</span><small>${IDX.chapters.reduce((a, c) => a + c.n, 0)}</small>`;
  hb.onclick = () => { S.q = ''; $('#hSearch').value = ''; home(); };
  box.appendChild(hb);
  for (const sec of SECS) {
    const cs = IDX.chapters.filter(c => c.sec === sec); if (!cs.length) continue;
    const h = document.createElement('div'); h.className = 'hSec'; h.textContent = t('hs_' + sec); box.appendChild(h);
    for (const c of cs) {
      const b = document.createElement('button'); b.dataset.c = c.id;
      b.innerHTML = `<span>${esc(c.name)}${ar(c.name, '<em>', '</em>')}</span><small>${c.n}</small>`;
      b.onclick = () => { S.q = ''; $('#hSearch').value = ''; gallery(c.id); };
      box.appendChild(b);
    }
  }
}
function markNav() {
  const cur = S.mod || (S.q ? '' : S.ch || 'home');
  for (const [id, v] of TOP) $(id).classList.toggle('on', cur === v);
  for (const b of $('#hNav').querySelectorAll('button')) b.classList.toggle('on', !S.mod && b.dataset.c === (S.ch || ''));
}

/* top-bar buttons. S.mod: '' = by chapter, 'e' = electron micrographs, 'l' = light micrographs (index field k: e, l, b both, d drawing) */
const TOP = [['#goHome', 'home'], ['#goEm', 'e'], ['#goLm', 'l']];
const inMod = (c, n) => !S.mod || c.k[n] === S.mod || c.k[n] === 'b';
const modList = (c, m) => [...c.k].flatMap((k, n) => (k === m || k === 'b' ? [n] : []));
function wireTop() {
  const cnt = (m) => IDX.chapters.reduce((a, c) => a + modList(c, m).length, 0);
  const N = [IDX.chapters.reduce((a, c) => a + c.n, 0), cnt('e'), cnt('l')];
  TOP.forEach(([id, v], j) => {
    $(id).querySelector('i').textContent = N[j];
    $(id).onclick = () => { S.q = ''; $('#hSearch').value = ''; if (v === 'home') home(); else if (v.length === 1) modGallery(v); else gallery(v); };
  });
}
function modGallery(m) {
  S.ch = null; S.i = -1; S.mod = m; markNav(); stopQuiz(true);
  $('#hViewer').hidden = true; $('#hGal').hidden = false; $('#hLabsBox').hidden = true;
  const g = $('#hGal'), all = IDX.chapters.map(c => [c, modList(c, m)]).filter(x => x[1].length), total = all.reduce((a, x) => a + x[1].length, 0), cap = total > 600 ? 12 : 1e9;
  g.innerHTML = `<header><small>${esc(t('histo'))}</small><h2>${esc(t(m === 'e' ? 'm_em' : 'm_lm'))}</h2><p>${esc(t('h_count', total))}</p></header>`;
  for (const [c, L] of all) {
    const box = document.createElement('div'); box.className = 'hSub';
    const h = document.createElement('h3'); h.textContent = `${c.name} · ${L.length}`; box.appendChild(h);
    const grid = document.createElement('div'); grid.className = 'hGrid'; box.appendChild(grid);
    const add = (a) => a.forEach(n => grid.appendChild(tile(c.id, n, c.titles[n])));
    if (L.length <= cap + 1) add(L);
    else {
      add(L.slice(0, cap - 1));
      const b = document.createElement('button'); b.className = 'hTile hMore'; b.textContent = t('h_showall', L.length);
      b.onclick = () => { b.remove(); add(L.slice(cap - 1)); }; grid.appendChild(b);
    }
    g.appendChild(box);
  }
  g.scrollTop = 0;
}

/* ---------------------------------------------------------------- gallery */
const thumbStyle = (cid, n) => {
  const T = IDX.thumb, x = (n % T.cols) * T.w, y = Math.floor(n / T.cols) * T.h;
  return `background-image:url(${DIR}thumb/${cid}.webp?v=ui58);background-position:-${x}px -${y}px`;
};
function tile(cid, n, title, sub) {
  const d = document.createElement('button'); d.className = 'hTile';
  d.innerHTML = `<i style="${thumbStyle(cid, n)}"></i><span>${esc(title)}</span>${sub ? `<small>${esc(sub)}</small>` : ''}`;
  d.onclick = () => openImage(cid, n);
  return d;
}
function gallery(cid) {
  S.ch = cid; S.i = -1; S.mod = ''; markNav(); stopQuiz(true);
  const c = IDX.chapters.find(x => x.id === cid);
  $('#hViewer').hidden = true; $('#hGal').hidden = false; $('#hLabsBox').hidden = true;
  const g = $('#hGal'); g.innerHTML = `<header><small>${esc(t('hs_' + c.sec))}</small><h2>${esc(c.name)}${ar(c.name, ' <em>', '</em>')}</h2><p>${esc(t('h_count', c.n))}</p></header>`;
  for (const tp of c.topics) {
    if (c.topics.length > 1 || tp.name !== c.name) { const h = document.createElement('h3'); h.textContent = tp.name; g.appendChild(h); }
    let grid = null, sub = null;
    for (const n of tp.items) {
      const sb = c.subs[n] || '';
      if (!grid || sb !== sub) {
        sub = sb;
        if (sb) { const h4 = document.createElement('h4'); h4.textContent = sb; g.appendChild(h4); }
        grid = document.createElement('div'); grid.className = 'hGrid'; g.appendChild(grid);
      }
      grid.appendChild(tile(cid, n, c.titles[n]));
    }
  }
  g.scrollTop = 0; say('gallery', { id: cid, c, box: g });
}
function home() {
  S.ch = null; S.i = -1; S.mod = ''; markNav(); stopQuiz(true);
  $('#hViewer').hidden = true; $('#hGal').hidden = false; $('#hLabsBox').hidden = true;
  const g = $('#hGal'), total = IDX.chapters.reduce((a, c) => a + c.n, 0);
  g.innerHTML = `<header class="hero"><small>${esc(t('histo'))}</small><h2>${esc(t('h_title'))}</h2><p>${esc(t('h_intro', total, IDX.chapters.length))}</p></header>`;
  for (const sec of SECS) {
    const cs = IDX.chapters.filter(c => c.sec === sec); if (!cs.length) continue;
    const h = document.createElement('h3'); h.textContent = t('hs_' + sec); g.appendChild(h);
    const grid = document.createElement('div'); grid.className = 'hGrid big';
    for (const c of cs) {
      const d = document.createElement('button'); d.className = 'hTile';
      d.innerHTML = `<i style="${thumbStyle(c.id, c.cover || 0)}"></i><span>${esc(c.name)}${ar(c.name, '<em>', '</em>')}</span><small>${esc(t('h_count', c.n))}</small>`;
      d.onclick = () => gallery(c.id); grid.appendChild(d);
    }
    g.appendChild(grid);
  }
  g.scrollTop = 0; say('home', { box: g });
}
async function search(q) {
  S.q = q.trim().toLowerCase();
  if (!S.q && S.mod) { modGallery(S.mod); return; }
  S.mod = '';
  if (!S.q) { S.ch ? gallery(S.ch) : home(); return; }
  const my = ++sTurn, alts = (await expand(S.q)).map(x => x.split(/\s+/)); if (my !== sTurn) return;
  $('#hViewer').hidden = true; $('#hGal').hidden = false; $('#hLabsBox').hidden = true; S.i = -1; markNav();
  const g = $('#hGal'); g.innerHTML = '';
  const grid = document.createElement('div'); grid.className = 'hGrid'; let n = 0;
  for (const c of IDX.chapters) c.words.forEach((w, k) => {
    if (n < 240 && alts.some(A => A.every(x => w.includes(x)))) { grid.appendChild(tile(c.id, k, c.titles[k], c.name)); n++; }
  });
  g.innerHTML = `<header><h2>${esc(t('h_results', n))}</h2></header>`;
  if (n) g.appendChild(grid); else g.insertAdjacentHTML('beforeend', `<p class="hint">${esc(t('h_none'))}</p>`);
}

/* ---------------------------------------------------------------- viewer */
async function openImage(cid, n, keepQuiz) {
  if (!keepQuiz) stopQuiz(true); sTurn++;
  const C = await chap(cid), it = C.items[n];
  S.ch = cid; S.i = n; S.on.clear(); S.hover = -1; S.rev.clear(); S.nh = -1; markNav(); testBar(it);
  $('#hGal').hidden = true; $('#hViewer').hidden = false; $('#hBusy').hidden = false;
  const c = IDX.chapters.find(x => x.id === cid);
  $('#hTitle').innerHTML = `<small>${esc(c.name)} › ${esc(it.topic)}${it.sub ? ' › ' + esc(it.sub) : ''}</small><b>${esc(it.t)}</b>`;
  $('#hCv').setAttribute('role', 'img'); $('#hCv').setAttribute('aria-label', it.t);
  const L = S.mod ? modList(c, S.mod) : null;
  $('#hPos').textContent = L ? `${L.indexOf(n) + 1} / ${L.length}` : `${n + 1} / ${C.items.length}`;
  const credit = it.src === 'hpa' || it.src === 'gtex' || it.src === 'um' || it.src === 'oa' ? `${it.by}, ${t('h_adapted')}` : it.src === 'commons' ? `${it.by} · Wikimedia Commons${it.labels.length ? `, ${t('h_adapted')}` : ''}` : it.src === 'umsl' ? (it.by ? `${it.by} · ` : '') + t('h_cred_sl') : it.src === 'michigan' ? t('h_cred_um') : t('h_cred_vcu');
  $('#hDesc').innerHTML = `<p>${esc(it.desc)}</p><small>${esc(credit)} · ${!it.lic ? '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>' : it.lu ? `<a href="${esc(it.lu)}" target="_blank" rel="noopener">${esc(it.lic)}</a>` : esc(it.lic)} · <a href="${esc(it.link)}" target="_blank" rel="noopener">${esc(t('h_source'))}</a></small>`;
  labelsPanel(it); say('image', { id: cid, n, it, k: c.k[n], quiz: !!S.quiz });
  try {
    const [im, sp] = await Promise.all([loadImg(`${store(cid)}img/${it.id}.webp?v=${VER}`), it.labels.length ? loadImg(`${store(cid)}lab/${it.id}.webp?v=${VER}`) : null]);
    if (S.ch !== cid || S.i !== n) return;
    img = im; spr = sp; sprData = null;
    if (sp) { const o = document.createElement('canvas'); o.width = sp.width; o.height = sp.height; const og = o.getContext('2d', { willReadFrequently: true }); og.drawImage(sp, 0, 0); sprData = og.getImageData(0, 0, o.width, o.height).data; }
    fit(); draw();
  } finally { $('#hBusy').hidden = true; }
  // warm the cache for the next image
  const nx = C.items[n + 1]; if (nx) { new Image().src = `${store(cid)}img/${nx.id}.webp?v=${VER}`; }
}
function labelsPanel(it) {
  $('#hLabsBox').hidden = !it.labels.length;
  const ul = $('#hLabs'); ul.innerHTML = '';
  it.labels.forEach((L, k) => {
    const li = document.createElement('li'); li.dataset.k = k; li.style.paddingInlineStart = `${10 + L.l * 14}px`;
    li.innerHTML = esc(L.t) + ar(L.t, '<em>', '</em>');
    li.onclick = () => { if (S.quiz) return; S.on.has(k) ? S.on.delete(k) : S.on.add(k); paintList(); draw(); };
    li.onmouseenter = () => { if (S.quiz) return; S.hover = k; draw(); };
    li.onmouseleave = () => { S.hover = -1; draw(); };
    ul.appendChild(li);
  });
  paintList();
}
// labels marked m dim the rest of the picture, so "show all" leaves them out; they still work one at a time
const shown = (L, k) => (S.all && !L.m) || S.on.has(k);
function paintList() { if (!CH[S.ch]?.items[S.i]) return; for (const li of $('#hLabs').children) li.classList.toggle('on', shown(CH[S.ch]?.items[S.i].labels[+li.dataset.k], +li.dataset.k)); }
function step(d) {
  if (S.i < 0) return;
  const c = IDX.chapters.find(x => x.id === S.ch); let k = S.i + d;
  while (k >= 0 && k < c.n && !inMod(c, k)) k += d;
  if (k >= 0 && k < c.n) openImage(S.ch, k);
}

/* drawing, zoom and pan */
function fit() {
  const r = cv.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
  cv.width = Math.round(r.width * dpr); cv.height = Math.round(r.height * dpr);
  S.zoom = 1; S.px = 0; S.py = 0;
}
function base() {
  const s = Math.min(cv.width / img.width, cv.height / img.height) * S.zoom;
  return { s, x: (cv.width - img.width * s) / 2 + S.px, y: (cv.height - img.height * s) / 2 + S.py };
}
function draw() {
  cancelAnimationFrame(raf);
  raf = requestAnimationFrame(() => {
    if (!img || !cv) return;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, cv.width, cv.height);
    const B = base(); g.imageSmoothingQuality = 'high';
    g.drawImage(img, B.x, B.y, img.width * B.s, img.height * B.s);
    const it = CH[S.ch]?.items[S.i]; if (it) covers(it, B); if (it?.mpp) ruler(it, B); if (!spr || !it) return;
    const show = (k) => shown(it.labels[k], k) || S.hover === k || (S.quiz && S.quiz.k === k);
    it.labels.forEach((L, k) => {
      if (!show(k)) return;
      g.globalAlpha = S.hover === k && !shown(it.labels[k], k) ? 0.85 : 1;
      g.drawImage(spr, L.sx, L.sy, L.sw, L.sh, B.x + L.x * B.s, B.y + L.y * B.s, L.w * B.s, L.h * B.s);
    });
    g.globalAlpha = 1;
    if (S.quiz && !S.quiz.done) return;   // names on the image would give the answer away
    const dpr = cv.width / cv.getBoundingClientRect().width, fs = Math.round(13 * dpr);
    g.font = `600 ${fs}px Inter, system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 4 * dpr;
    it.labels.forEach((L, k) => {
      if (!L.p || !show(k)) return;
      const hw = g.measureText(L.t).width / 2 + 4 * dpr, x0 = B.x + L.p[0] * B.s, y = B.y + L.p[1] * B.s;
      const x = S.zoom === 1 ? Math.max(hw, Math.min(cv.width - hw, x0)) : x0;
      g.strokeStyle = 'rgba(255,255,255,.95)'; g.strokeText(L.t, x, y); g.fillStyle = '#10131c'; g.fillText(L.t, x, y);
    });
  });
}
/* scale bar: only on pictures whose scale is known from the scanner */
function ruler(it, B) {
  const d = cv.width / cv.getBoundingClientRect().width, u = it.mpp / B.s, n = nice(u * 150 * d), l = n / u, x = 16 * d, y = cv.height - 18 * d, tx = n >= 1000 ? `${n / 1000} mm` : `${n} µm`;
  g.font = `700 ${13 * d}px Inter, system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'bottom'; g.lineJoin = 'round'; g.fillStyle = 'rgba(255,255,255,.86)'; g.beginPath(); if (g.roundRect) g.roundRect(x - 9 * d, y - 25 * d, l + 18 * d, 33 * d, 8 * d); else g.rect(x - 9 * d, y - 25 * d, l + 18 * d, 33 * d); g.fill();
  g.fillStyle = '#10131c'; g.fillRect(x, y - 4 * d, l, 4 * d); g.fillRect(x, y - 8 * d, 2 * d, 8 * d); g.fillRect(x + l - 2 * d, y - 8 * d, 2 * d, 8 * d); g.fillText(tx, x + l / 2, y - 7 * d);
}
const nice = (u) => { const p = 10 ** Math.floor(Math.log10(u)); return [5, 2, 1].map(k => k * p).find(k => k <= u); };
/* self-test on pictures whose names are printed in them: the names are covered and shown again one by one */
let mean = null;
function testBar(it) { $('#hNmBar').hidden = !it.hid; $('#hPrint').textContent = t('rad_names'); $('#hPrint').classList.toggle('on', S.NM && !S.test); $('#hTest').classList.toggle('on', S.test); $('#hDesc').classList.toggle('veil', S.test && !!it.hid); }
function covers(it, B) {
  if (!it.hid) return;
  const d = cv.width / (cv.getBoundingClientRect().width || 1);
  const cover = !S.test && !S.NM && !!it.hid;
  if (cover) { g.font = `800 ${11 * d}px system-ui,sans-serif`; g.textBaseline = 'middle'; g.textAlign = 'center'; mean ||= document.createElement('canvas'); mean.width = mean.height = 1; const m = mean.getContext('2d', { willReadFrequently: true });
    it.hid.forEach((b, k) => { if (S.nh === k || S.rev.has(k)) return; const sx = b[0] / 1000 * img.width, sy = b[1] / 1000 * img.height, sw = (b[2] - b[0]) / 1000 * img.width, sh = (b[3] - b[1]) / 1000 * img.height, x = B.x + sx * B.s, y = B.y + sy * B.s, w = sw * B.s, h = sh * B.s; if (sw < 1 || sh < 1) return; const q = Math.max(4, sh * 0.5); m.drawImage(img, Math.max(0, sx - q), Math.max(0, sy - q), sw + 2 * q, sh + 2 * q, 0, 0, 1, 1); const c = m.getImageData(0, 0, 1, 1).data;
      g.beginPath(); if (g.roundRect) g.roundRect(x, y, w, h, Math.min(5 * d, h / 3)); else g.rect(x, y, w, h); g.fillStyle = `rgb(${c[0]},${c[1]},${c[2]})`; g.fill(); g.lineWidth = d; g.strokeStyle = 'rgba(201,151,74,.95)'; g.stroke(); if (h > 8 * d) { g.fillStyle = (c[0] + c[1] + c[2]) > 380 ? 'rgba(40,30,10,.75)' : 'rgba(255,240,205,.85)'; g.fillText('?', x + w / 2, y + h / 2 + 0.5 * d); } }); }
  if (!S.test) return;
  g.font = `800 ${12 * d}px system-ui,sans-serif`; g.textBaseline = 'middle'; g.textAlign = 'center';
  it.hid.forEach((b, k) => {
    if (S.rev.has(k)) return;
    const x = B.x + b[0] / 1000 * img.width * B.s, y = B.y + b[1] / 1000 * img.height * B.s, w = (b[2] - b[0]) / 1000 * img.width * B.s, h = (b[3] - b[1]) / 1000 * img.height * B.s;
    g.beginPath(); if (g.roundRect) g.roundRect(x, y, w, h, Math.min(5 * d, h / 3)); else g.rect(x, y, w, h);
    g.fillStyle = S.nh === k ? '#e4c07e' : '#c9974a'; g.fill(); g.lineWidth = d; g.strokeStyle = '#5b3d0d'; g.stroke();
    if (h > 9 * d) { g.fillStyle = '#2a1d07'; g.fillText('?', x + w / 2, y + h / 2 + 0.5 * d); }
  });
}
function coverAt(ev) {
  const it = CH[S.ch]?.items[S.i]; if (!it || !img || !it.hid || (!S.test && S.NM)) return -1;
  const r = cv.getBoundingClientRect(), d = cv.width / r.width, B = base(), u = ((ev.clientX - r.left) * d - B.x) / (img.width * B.s) * 1000, v = ((ev.clientY - r.top) * d - B.y) / (img.height * B.s) * 1000, e = 6;
  return it.hid.findIndex((q, k) => !S.rev.has(k) && u > q[0] - e && u < q[2] + e && v > q[1] - e && v < q[3] + e);
}
function hit(ev, wide) {   // which label's arrow or outline is under the pointer; hidden ones answer too, from a little further away
  if (!sprData || S.quiz || !CH[S.ch]?.items[S.i]) return -1;
  const it = CH[S.ch]?.items[S.i], r = cv.getBoundingClientRect(), dpr = cv.width / r.width, B = base();
  const ix = ((ev.clientX - r.left) * dpr - B.x) / B.s, iy = ((ev.clientY - r.top) * dpr - B.y) / B.s;
  for (let k = it.labels.length - 1; k >= 0; k--) {
    const L = it.labels[k]; if (!wide && !shown(L, k)) continue; if (wide && (L.m || shown(L, k))) continue; const R = wide ? 8 * dpr / B.s : 3, st = wide ? R / 2 : 3; if (ix < L.x - R || iy < L.y - R || ix > L.x + L.w + R || iy > L.y + L.h + R) continue;
    for (let dy = -R; dy <= R; dy += st) for (let dx = -R; dx <= R; dx += st) {
      const x = Math.round((ix + dx - L.x) * L.sw / L.w), y = Math.round((iy + dy - L.y) * L.sh / L.h);
      if (x < 0 || y < 0 || x >= L.sw || y >= L.sh) continue;
      if (sprData[((L.sy + y) * spr.width + L.sx + x) * 4 + 3] > 60) return k;
    }
  }
  return -1;
}
function wire() {
  cv = $('#hCv'); g = cv.getContext('2d');
  const pts = new Map(); let drag = null, pinch = null;
  cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, e); if (pts.size === 1) drag = { x: e.clientX, y: e.clientY, px: S.px, py: S.py }; else { drag = null; const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), z: S.zoom }; } });
  cv.addEventListener('pointermove', (e) => {
    if (pts.has(e.pointerId)) pts.set(e.pointerId, e);
    const dpr = cv.width / cv.getBoundingClientRect().width;
    if (pinch && pts.size === 2) { const [a, b] = [...pts.values()]; S.zoom = Math.max(1, Math.min(12, pinch.z * Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY) / pinch.d)); draw(); return; }
    if (drag) { S.px = drag.px + (e.clientX - drag.x) * dpr; S.py = drag.py + (e.clientY - drag.y) * dpr; cv.style.cursor = 'grabbing'; draw(); return; }
    const nk = coverAt(e); if (nk !== S.nh) { S.nh = nk; draw(); }
    if (nk >= 0) { $('#hTip').hidden = true; cv.style.cursor = 'pointer'; return; }
    let k = hit(e); const tip = $('#hTip'); { const h = k < 0 && !S.quiz ? hit(e, true) : -1; if (h !== S.hover) { S.hover = h; draw(); } if (k < 0) k = h; }
    if (k >= 0) { const L = CH[S.ch]?.items[S.i].labels[k]; tip.innerHTML = esc(L.t) + ar(L.t, '<em>', '</em>'); tip.hidden = false; const r = $('#histoView').getBoundingClientRect(); tip.style.left = `${e.clientX - r.left + 14}px`; tip.style.top = `${e.clientY - r.top + 14}px`; cv.style.cursor = 'help'; }
    else { tip.hidden = true; cv.style.cursor = 'grab'; }
  });
  const up = (e) => { pts.delete(e.pointerId); if (pts.size < 2) pinch = null; if (!pts.size) { drag = null; cv.style.cursor = 'grab'; } };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('wheel', (e) => {
    e.preventDefault(); if (!img) return;
    const r = cv.getBoundingClientRect(), dpr = cv.width / r.width, mx = (e.clientX - r.left) * dpr, my = (e.clientY - r.top) * dpr;
    const B0 = base(), ix = (mx - B0.x) / B0.s, iy = (my - B0.y) / B0.s;
    S.zoom = Math.max(1, Math.min(12, S.zoom * Math.exp(-e.deltaY * 0.0015)));
    const B1 = base(); S.px += mx - (B1.x + ix * B1.s); S.py += my - (B1.y + iy * B1.s);
    if (S.zoom === 1) { S.px = 0; S.py = 0; }
    draw();
  }, { passive: false });
  cv.addEventListener('dblclick', () => { S.zoom = 1; S.px = 0; S.py = 0; draw(); });
  new ResizeObserver(() => { if (img && !$('#hViewer').hidden) { const z = S.zoom, x = S.px, y = S.py; fit(); S.zoom = z; S.px = x; S.py = y; draw(); } }).observe(cv);
  let at = null;
  cv.addEventListener('pointerdown', (e) => { at = [e.clientX, e.clientY]; });
  cv.addEventListener('click', (e) => { if (!at || Math.hypot(e.clientX - at[0], e.clientY - at[1]) > 6) return; const k = coverAt(e); if (k >= 0) { S.rev.add(k); S.nh = -1; draw(); } else if (!S.test && !S.quiz) { const h = hit(e, true); if (h >= 0) { S.on.add(h); S.hover = -1; paintList(); draw(); } } });
  $('#hPrint').onclick = () => { S.NM = !S.NM; keepNames(S.NM); S.test = false; S.nh = -1; S.rev.clear(); testBar(CH[S.ch].items[S.i]); draw(); };
  $('#hTest').onclick = () => { S.test = !S.test; S.nh = -1; S.rev.clear(); testBar(CH[S.ch].items[S.i]); draw(); };
  $('#hBack').onclick = () => S.mod ? modGallery(S.mod) : S.q ? search(S.q) : S.ch ? gallery(S.ch) : home();
  $('#hPrev').onclick = () => step(-1); $('#hNext').onclick = () => step(1);
  $('#hZin').onclick = () => { S.zoom = Math.min(12, S.zoom * 1.4); draw(); };
  $('#hZout').onclick = () => { S.zoom = Math.max(1, S.zoom / 1.4); if (S.zoom === 1) { S.px = S.py = 0; } draw(); };
  $('#hAll').onchange = (e) => { S.all = e.target.checked; paintList(); draw(); };
  $('#hClear').onclick = () => { S.on.clear(); S.all = false; $('#hAll').checked = false; paintList(); draw(); };
  $('#hSearch').oninput = (e) => search(e.target.value);
  $('#hQuiz').onclick = () => S.quiz ? stopQuiz() : startQuiz();
  document.addEventListener('keydown', (e) => {
    if ($('#histoView').hidden || e.target.matches('input,textarea,select')) return;
    if (e.key === 'ArrowRight') step(document.dir === 'rtl' ? -1 : 1);
    else if (e.key === 'ArrowLeft') step(document.dir === 'rtl' ? 1 : -1);
    else if (e.key === 'Escape' && !$('#hViewer').hidden) $('#hBack').click();
  });
}

/* ---------------------------------------------------------------- quiz: name the highlighted structure */
async function startQuiz() {
  S.mod = '';
  S.quiz = { k: -1 }; S.score = [0, 0]; $('#hQuiz').textContent = t('h_quiz_stop'); await nextQ();
}
function stopQuiz(silent) {
  if (!S.quiz) return; S.quiz = null; $('#hQ').innerHTML = ''; $('#hQuiz').textContent = t('h_quiz');
  $('#hLabs').classList.remove('hide');
  if (!silent) draw();
}
const SYN = [/erythrocyte|red blood cell|red cell|\brbcs?\b/i, /leu[ck]ocyte|white blood cell|\bwbcs?\b|lymphocyte|monocyte|neutrophil|eosinophil|basophil|granulocyte/i, /platelet|thrombocyte/i, /vestibular membrane|reissner/i, /organ of corti|spiral organ|hair cell|pillar|phalangeal/i,
  /cochlear duct|scala media/i, /tarsal gland|meibomian/i, /trabecular meshwork|spaces of fontana/i, /nucle|chromat|lobe of the/i, /vessel|arter|vein|venule|capillar|sinusoid|lumen/i, /adipo|\bfat\b/i, /goblet|mucous cell/i, /epitheli|mucosa|epidermis/i];
const twin = (a, b) => SYN.slice(0, 1).concat(SYN.slice(2, 4), SYN.slice(5, 8), /^(epithelium|mucosa|enterocytes?|simple columnar epithelium|columnar epithelium)$/i).some(r => r.test(a) && r.test(b));   // two names of one structure
const stems = (x) => x.toLowerCase().split(/[^a-z0-9]+/).filter(w => w.length > 3 && !/^(cells?|layers?|with|from|green|yellow|blue)$/.test(w)).map(w => w.slice(0, 5));
// whole and part: an arrow on the part also lies in the whole, so the two never stand together as options
const PART = [[/thyroid follicle/i, /colloid|follicular cell/i], [/^(((round|flat|oval|small|large|acinar cell) )?nucle(us|i|olus)|cytoplasm|cell bod|lobe of the nucleus|.*granules)/i, /cell|neuron|fib(er|re)|oocyte|cyte|phil|epitheli|\btubule|macrophage/i], [/nucleolus/i, /nucleus/i],
  [/lumen|cavity|secretion|red (blood )?cells|blood clot|air space/i, /^(?!.*(lumen|cavity|secretion)).*(vessel|arter|vein|venule|capillar|duct|bronch|tubule|gland|alveol|crypt|ureter|follicle|antrum|calyx|pelvis|acin|sinus)/i], [/renal corpuscle/i, /glomerul|urinary space|macula|bowman|pole/i],
  [/lymph|white pulp|thymic|thymus|cortex|thymocyte/i, /lymphocyte|germinal|mantle|thymocyte|nodule|follicle|cortex|lymphoid/i], [/connective|stroma|interstiti/i, /lamina propria|dermis|submucosa|adventitia|collagen|septum|stroma|capsule|mysium|fat|adipo|fibro|elastic|reticular fib|perichond|perioste|mesentery|dermal papilla|trabecula|interstiti|connective/i],
  [/dermis|lamina propria|adventitia|submucosa|perichondrium|capsule/i, /collagen|elastic|fib(er|re)|papilla|fibroblast/i], [/exocrine|acin/i, /exocrine|acin|lobule|zymogen/i], [/hair/i, /hair/i], [/epitheli|mucosa|epidermis/i, /umbrella|surface cell|basal|goblet|cilia|brush|epitheli|basket|keratino|melanocyte|spin|corneum|columnar|squamous|ridge|granulosum|(pale|upper|middle|deep|epithelial|shed) cells|living|cuboidal/i],
  [/mucosa|villus|villi|fold|wall|pits/i, /villi|villus|epitheli|gland|goblet|crypt|mucosa|fold|muscle|tunica|lamina|pits/i], [/proximal|tubule/i, /brush|tubul|proximal|distal|collecting/i], [/cartilage|nasal septum/i, /cartilage|chondro|lacuna|matrix|canal/i], [/bone|osteon|lamella/i, /bone|osteo|lacuna|canal|lamella|matrix/i],
  [/renal (cortex|medulla|papilla)|medullary ray/i, /renal papilla|renal medulla|tubul|corpuscle|glomerul|ray|vasa|duct/i], [/ovarian cortex|follicle/i, /follicle|antrum|granulosa|oocyte|zona|theca|stroma/i], [/lens/i, /lens/i], [/optic/i, /axon|optic|nerve/i], [/microtubule/i, /microtubule/i], [/fat|adipo/i, /fat|adipo/i],
  [/fascicle|muscle|media|muscularis/i, /muscle fib|muscle cell|fib(er|re)s cut|bundle|fascicle|smooth muscle|muscularis|media/i], [/hippocampus/i, /dentate/i], [/isogenous|group of chondro/i, /chondrocyte|isogenous/i], [/spindle/i, /muscle/i], [/pinealocyte/i, /pinealocyte/i], [/^(tear|split|crack|fold) /i, /^(tear|split|crack|fold) /i], [/glass/i, /glass/i], [/film|strand of/i, /film|strand of/i], [/^lumen|blood space/i, /in the lumen|blood space|^lumen/i], [/villus|villi/i, /mesenchyme|trophoblast|villus|villi/i], [/gland|lobule/i, /cells|acin|duct|lobule|gland|alveol|follicle/i], [/nerve|ganglion|fascicle|white matter/i, /nerve fib|axon|myelin|ganglion|satellite|fib(er|re)/i], [/molecular layer|granular layer|gr[ae]y matter|cortex|neuropil/i, /purkinje|granule cell|neuron|neuropil|cortex/i]];
const IF = /\((green|red|blue|yellow-green)\)$/;   // immunofluorescence names stay together
const partOf = (a, b) => PART.some(([w, p]) => (w.test(a) && p.test(b)) || (w.test(b) && p.test(a)));
const alike = (a, b) => { const B = stems(b); return stems(a).some(w => B.includes(w)) || SYN.some(r => r.test(a) && r.test(b)); };
async function nextQ() {
  const pool = IDX.chapters.filter(c => !S.ch || c.id === S.ch);
  const c = pool[Math.floor(Math.random() * pool.length)], C = await chap(c.id);
  const NOQ = /\bnext image|shown? (in|on) |^(illustration|overlay|image source|section location|stages?|enlargement|classify|light microscopy|electron microscopy|magnification|resolution|non-resolved structures|resolved structures|sections?|sectioning|days .*|graphic: .*|sarcomere overlay|inset .*)$|^illustration /i;   // notes, not structures
  const fair = (it) => it.labels.map((l, k) => k).filter(k => !NOQ.test(it.labels[k].t) && !it.t.toLowerCase().includes(it.labels[k].t.toLowerCase()));   // the title must not name the answer
  const cand = C.items.map((it, n) => [it, n]).filter(([it]) => it.labels.length >= 2 && it.src !== 'umsl' && fair(it).length);
  if (!cand.length) return;
  const [it, n] = cand[Math.floor(Math.random() * cand.length)];
  const F = fair(it), k = F[Math.floor(Math.random() * F.length)], ans = it.labels[k].t;
  // wrong answers: first the other structures of the same image, then names of the chapter that share no word or synonym with the answer
  const low = ans.toLowerCase(), ok1 = (x) => x.toLowerCase() !== low && !NOQ.test(x) && !twin(x, ans) && !partOf(x, ans), pick = (a) => a.splice(Math.floor(Math.random() * a.length), 1)[0];
  const near = [...new Set(it.labels.map(l => l.t))].filter(x => ok1(x) && !low.includes(x.toLowerCase()) && !x.toLowerCase().includes(low));
  const far = [...new Set(C.items.filter(x => x.src !== 'umsl').flatMap(x => x.labels.map(l => l.t)))].filter(x => ok1(x) && !alike(x, ans) && !near.includes(x) && IF.test(x) === IF.test(ans));
  const opts = [ans]; while (opts.length < 4 && (near.length || far.length)) { const x = pick(near.length ? near : far); if (!opts.some(o => o.toLowerCase() === x.toLowerCase() || twin(o, x))) opts.push(x); }
  opts.sort(() => Math.random() - 0.5);
  S.quiz = { k: -1, ans, done: false };
  await openImage(c.id, n, true);
  S.quiz.k = k; S.on.clear(); S.all = false; $('#hAll').checked = false; $('#hLabs').classList.add('hide'); draw();
  const box = $('#hQ'); box.innerHTML = `<p class="qh">${esc(t('h_which'))}</p><div class="qopts"></div><p class="qfb"></p>`;
  for (const o of opts) {
    const b = document.createElement('button'); b.textContent = o;
    b.onclick = () => {
      if (S.quiz.done) return; S.quiz.done = true; S.score[1]++;
      const ok = o === ans; if (ok) S.score[0]++;
      for (const x of box.querySelectorAll('.qopts button')) { x.disabled = true; if (x.textContent === ans) x.classList.add('ok'); else if (x === b) x.classList.add('bad'); }
      box.querySelector('.qfb').textContent = `${ok ? t('correct') : t('qb_wrong', ans)} · ${t('score', `${S.score[0]}/${S.score[1]}`)}`;
      $('#hLabs').classList.remove('hide'); draw();
      const nb = document.createElement('button'); nb.className = 'gold'; nb.textContent = t('next'); nb.onclick = nextQ; box.appendChild(nb);
    };
    box.querySelector('.qopts').appendChild(b);
  }
}

/* ---------------------------------------------------------------- entry points */
export const api = { index: () => IDX, chapter: chap, image: openImage, gallery, home, thumb: thumbStyle, item: () => CH[S.ch]?.items[S.i], here: () => [S.ch, S.i], refresh: () => { if (img && !$('#hViewer').hidden) { fit(); draw(); } } };
/* direct addresses: #chapter=organs_urinary and #image=organs_urinary.12 (the number counts from 1) */
function fromHash() {
  const m = /^#(chapter|image)=([a-z_]+)(?:\.(\d+))?$/.exec(location.hash), c = m && IDX && IDX.chapters.find(x => x.id === m[2]); if (!c) return false;
  if (m[1] === 'image' && m[3] >= 1 && m[3] <= c.n) openImage(c.id, m[3] - 1); else gallery(c.id); return true;
}
addEventListener('hashchange', fromHash);
export async function openHisto() {
  if (location.protocol === 'app:') return;   // website only
  if (!started) { started = true; wire(); }
  if (!IDX) { $('#hBusy').hidden = false; const names = lang() === 'ar' ? Promise.race([terms(), new Promise(r => setTimeout(r, 1500))]) : 0; IDX = await (await get('index.json')).json(); await names; $('#hBusy').hidden = true; buildNav(); wireTop(); if (!fromHash()) home(); }
  else if (S.i >= 0 && img) { fit(); draw(); }
}
export function histoLang() {
  if (!IDX) return;
  buildNav(); markNav();
  if (S.i >= 0) openImage(S.ch, S.i, !!S.quiz); else if (S.mod) modGallery(S.mod); else if (S.q) search(S.q); else if (S.ch) gallery(S.ch); else home();
  $('#hQuiz').textContent = t(S.quiz ? 'h_quiz_stop' : 'h_quiz');
}
addEventListener('atlasterms', () => { if (IDX && !S.quiz) histoLang(); });
