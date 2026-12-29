/* Lectures: the topics of the histology course as ready pictures with coloured names, notes and tables.
   Notes and tables: original text written for this atlas (data-les/). Pictures: the images of the atlas, each with its own licence and credit. */
import { t } from './i18n.js?v=ui58';
import { store } from './store.js?v=ui58';

const $ = (s) => document.querySelector(s);
const VER = 'l6', HV = 'h24', HJ = 'ui58', HD = 'data-histo/', LD = 'data-les/';
const COL = ['#ffd23f', '#4cc9f0', '#ff6b6b', '#7ae582', '#f78bd0', '#ff9f43', '#a78bfa', '#2ee6c5', '#f4f1de', '#c5e063', '#ff5da2', '#6ea8ff', '#e0a96d', '#b8f2e6', '#ffb3c1', '#d4bfff'];
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const rich = (x) => esc(x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
const JS = {}, json = (u) => JS[u] ||= fetch(u).then(r => { if (!r.ok) throw new Error(`${u}: ${r.status}`); return r.json(); }).catch(e => { delete JS[u]; throw e; });
const pic = (src) => new Promise((ok, no) => { const im = new Image(); im.decoding = 'async'; im.onload = () => ok(im); im.onerror = () => no(new Error(src)); im.src = src; });
let IDX = null, TH = null, cur = null, names = false, card = true, DOT = [], tr = 0, cv, g, V = { z: 1, x: 0, y: 0 }, im = null, LB = [], QA = null, solo = -1, hov = -1, raf = 0;

const index = async () => IDX ||= await json(`${LD}index.json?v=${VER}`);
const lec = (l) => json(`${LD}${IDX[l].id}.json?v=${VER}`);

/* ---------------------------------------------------------------- the list of lectures */
const hideMenu = () => { $('#lesMenu').hidden = true; };
export async function menu() {
  await index();
  $('#lesMenu').innerHTML = `<div class="lm"><div class="lt"><b>${esc(t('lectures'))}</b><div class="lk">${IDX.map((l, a) => `<button data-to="${a}">L${l.k}</button>`).join('')}</div><button id="lesMenuX" class="x" aria-label="Close">×</button></div>
    <div class="ll">${IDX.map((l, a) => `<section id="lesS${a}"><h3><i>${l.k}</i>${esc(l.t)}</h3><div>${l.q.map((q, b) => `<button data-go="${a}|${b}" class="${cur && cur.l === a && cur.i === b ? 'on' : ''}">${esc(q)}</button>`).join('')}</div></section>`).join('')}</div></div>`;
  $('#lesMenu').hidden = false; $('#lesMenu .ll button.on')?.scrollIntoView({ block: 'center' });
}
function step(d) {
  let { l, i } = cur; i += d;
  if (i < 0) { l--; if (l < 0) return menu(); i = IDX[l].q.length - 1; } else if (i >= IDX[l].q.length) { l++; i = 0; if (l >= IDX.length) return menu(); }
  go(l, i);
}

/* ---------------------------------------------------------------- one topic */
export async function go(l, i, k = 0) {
  const my = ++tr; await index(); if (!IDX[l]) return menu();
  const d = await lec(l), q = d.topics[i]; TH ||= (await json(`${HD}index.json?v=${HJ}`)); if (my !== tr) return; if (!q) return menu();
  cur = { l, i, q, d, k }; document.body.classList.add('lesson'); $('#lesView').hidden = false; hideMenu();
  try { history.replaceState(null, '', `#lecture=${IDX[l].k}.${i + 1}`); } catch { /* framed page */ }
  $('#lesPick').innerHTML = `<small>${esc(t('lectures'))} · L${IDX[l].k}</small><b>${esc(IDX[l].t)}</b>`;
  $('#lesTopic').innerHTML = IDX[l].q.map((x, n) => `<option value="${n}" ${n === i ? 'selected' : ''}>${n + 1}. ${esc(x)}</option>`).join('');
  strip(); await show(k);
}
function thumb(x) {
  if (x.f) return `background-image:url(${x.f}?v=${VER});background-size:cover;background-position:center`;
  const T = TH.thumb, n = x[1], r = Math.ceil(TH.chapters.find(c => c.id === x[0]).n / T.cols), w = 84, h = 56;
  return `background-image:url(${HD}thumb/${x[0]}.webp?v=${HJ});background-size:${T.cols * w}px ${r * h}px;background-position:-${(n % T.cols) * w}px -${Math.floor(n / T.cols) * h}px`;
}
function strip() { const P = cur.q.im, el = $('#lesStrip'); el.hidden = P.length < 2; el.innerHTML = P.map((x, n) => `<button data-k="${n}" style="${thumb(x)}" aria-label="Picture ${n + 1}"></button>`).join(''); }
async function show(k) {
  const my = ++tr, x = cur.q.im[k]; cur.k = k; solo = hov = -1; V = { z: 1, x: 0, y: 0 };
  [...$('#lesStrip').children].forEach((b, n) => b.classList.toggle('on', n === k)); $('#lesStrip').children[k]?.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  $('#lesBusy').hidden = false;
  try {
    let it; if (x.f) it = { t: x.t, desc: x.d || '', own: 1, labels: (x.l || []).map(a => ({ t: a[0], at: [a[1] / 100, a[2] / 100] })) }; else it = (await json(`${HD}${x[0]}.json?v=${HJ}`)).items[x[1]];
    if (my !== tr) return; cur.it = it; paintCard();
    const [a, s] = await Promise.all([pic(x.f ? `${x.f}?v=${VER}` : `${store(x[0])}img/${it.id}.webp?v=${HV}`), !x.f && it.labels.length ? pic(`${store(x[0])}lab/${it.id}.webp?v=${HV}`) : null]);
    if (my !== tr) return; im = a; LB = it.src === 'umsl' ? [] : it.labels.map((L, n) => prep(L, n, s)); QA = it.src === 'umsl' ? [it.labels, s] : null; for (let a = 0; a < LB.length; a++) if (LB[a].m && LB[a].pts.length) for (let b = a + 1; b < LB.length; b++) if (LB[b].m && LB[b].pts.length && Math.hypot(LB[b].pts[0][0] - LB[a].pts[0][0], LB[b].pts[0][1] - LB[a].pts[0][1]) < 0.03) LB[b].pts = [];
    paintNames(); draw();
  } catch (e) { console.error(e); } finally { if (my === tr) $('#lesBusy').hidden = true; }
}
// one name: its arrows or outline in its own colour, and the points a leader line may touch
function prep(L, n, s) {
  const o = { t: L.t, c: COL[n % COL.length], L, m: !!L.m, pts: [] };
  if (L.at) { o.pts = [L.at]; return o; }
  const c = document.createElement('canvas'); c.width = L.sw; c.height = L.sh; const q = c.getContext('2d', { willReadFrequently: true }); q.drawImage(s, L.sx, L.sy, L.sw, L.sh, 0, 0, L.sw, L.sh); o.cv = c;
  const D = q.getImageData(0, 0, L.sw, L.sh).data, st = Math.max(1, Math.round(Math.max(L.sw, L.sh) / 160));
  if (!o.m) {                                                              // a layer with a filled area (shade, inset drawing) is not an arrow: it keeps its colours and opens when its name is touched
    const rx = 15 * L.sw / L.w * im.width / 1440 | 0, ry = 15 * L.sh / L.h * im.width / 1440 | 0, on = (x, y) => x >= 0 && y >= 0 && x < L.sw && y < L.sh && D[(y * L.sw + x) * 4 + 3] > 30; let k = 0, n = 0;
    for (let y = 0; y < L.sh; y += st) for (let x = 0; x < L.sw; x += st) { n++; if (on(x, y) && on(x - rx, y) && on(x + rx, y) && on(x, y - ry) && on(x, y + ry)) k++; }
    if (k / n * L.w * L.h > 0.006 * im.width * im.height) { o.m = true; return o; }
  }
  if (/overlay|^all bands|^comparison|^illustration| vs /i.test(L.t)) { o.m = true; return o; }
  if (o.m) {                                                             // this layer darkens everything except the structure: the line goes to the clear part
    const P = [], q = Math.max(im.width, im.height) / 160; let n = 0, mx = 0, my = 0;
    for (let y = q / 2; y < im.height; y += q) for (let x = q / 2; x < im.width; x += q) { n++; const u = Math.floor((x - L.x) * L.sw / L.w), v = Math.floor((y - L.y) * L.sh / L.h); if (u < 0 || v < 0 || u >= L.sw || v >= L.sh || D[(v * L.sw + u) * 4 + 3] < 30) { P.push([x, y]); mx += x; my += y; } }
    if (P.length > 2 && P.length < n * 0.45) {                              // only one compact clear part can carry a line; the others show their place when they are touched
      let x0 = 1e9, x1 = 0, y0 = 1e9, y1 = 0; for (const p of P) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }
      mx /= P.length; my /= P.length; let b = P[0], d = 1e9; for (const p of P) { const e = Math.hypot(p[0] - mx, p[1] - my); if (e < d) { d = e; b = p; } }
      if (P.length > 0.5 * ((x1 - x0) / q + 1) * ((y1 - y0) / q + 1) && d < 2 * q) o.pts = [[b[0] / im.width, b[1] / im.height]];
    }
    return o;
  }
  for (let y = 0; y < L.sh; y += st) for (let x = 0; x < L.sw; x += st) if (D[(y * L.sw + x) * 4 + 3] > 120) o.pts.push([(L.x + (x + 0.5) * L.w / L.sw) / im.width, (L.y + (y + 0.5) * L.h / L.sh) / im.height]);
  q.globalCompositeOperation = 'source-in'; q.fillStyle = o.c; q.fillRect(0, 0, L.sw, L.sh); return o;
}
function credit(it) {
  const by = it.src === 'commons' ? `${it.by} · Wikimedia Commons` : it.src === 'umsl' ? (it.by ? `${it.by} · ` : '') + t('h_cred_sl') : it.src === 'michigan' ? t('h_cred_um') : it.by ? it.by : t('h_cred_vcu');
  return `${esc(by)}${by.includes(t('h_adapted')) ? '' : ', ' + esc(t('h_adapted'))} · ${!it.lic ? '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>' : it.lu ? `<a href="${esc(it.lu)}" target="_blank" rel="noopener">${esc(it.lic)}</a>` : esc(it.lic)} · <a href="${esc(it.link)}" target="_blank" rel="noopener">${esc(t('h_source'))}</a>`;
}
function paintCard() {
  const { q, it } = cur, el = $('#lesCard'), keep = el.dataset.q === `${cur.l}.${cur.i}` ? el.scrollTop : 0; $('#lesFacts').classList.toggle('on', card); el.hidden = !card; el.dataset.q = `${cur.l}.${cur.i}`; if (!card) { requestAnimationFrame(draw); return; }
  const tb = (q.tb || []).map(x => `<table><thead><tr>${x[0].map(c => `<th>${rich(c)}</th>`).join('')}</tr></thead><tbody>${x.slice(1).map(r => `<tr>${r.map(c => `<td>${rich(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`).join('');
  el.innerHTML = `<h2>${esc(q.t)}</h2>${(q.n || []).length ? `<ul>${q.n.map(x => `<li>${rich(x)}</li>`).join('')}</ul>` : ''}${tb}${(q.cl || []).length ? `<div class="cl"><b>Clinical</b><ul>${q.cl.map(x => `<li>${rich(x)}</li>`).join('')}</ul></div>` : ''}<div class="ti"><b>This picture</b><br>${it.src !== 'umsl' && it.desc ? `<p>${esc(it.desc)}</p>` : ''}<small>${it.own ? 'Drawn for this atlas' : credit(it)}</small></div>`;
  el.scrollTop = keep; requestAnimationFrame(draw);
}

/* ---------------------------------------------------------------- picture and names */
const phone = () => innerWidth <= 760;
/* names stay hidden until the pointer touches a structure; the choice of the reader is kept and is shared by the four atlases */
const allNames = () => { try { return localStorage.getItem('atlas.names') === 'all'; } catch { return false; } }, keepNames = (on) => { try { localStorage.setItem('atlas.names', on ? 'all' : 'hover'); } catch { /* storage blocked */ } };
names = allNames();
function paintNames() {
  const el = $('#lesNm'); el.innerHTML = LB.map((o, n) => `<button data-n="${n}" class="${o.m ? 'mk' : ''}"${o.m ? ' title="Touch the name to see its place"' : ''}><i style="--c:${o.c}"></i>${esc(o.t)}</button>`).join('');
  $('#lesNames').classList.toggle('on', names);
}
const vis = (n) => names && (solo >= 0 ? solo === n : !LB[n].m || hov === n), line = (n) => names && (solo >= 0 ? solo === n : true);
// the one name under the pointer, with its arrow or outline
function hint([n, X, Y], x0, y0, s, W) {
  const o = LB[n], L = o.L; if (o.cv) g.drawImage(o.cv, x0 + L.x * s, y0 + L.y * s, L.w * s, L.h * s);
  g.beginPath(); g.arc(X, Y, 5.5, 0, 7); g.fillStyle = o.c; g.fill(); g.lineWidth = 2; g.strokeStyle = '#000'; g.stroke();
  g.font = '650 14px system-ui,sans-serif'; g.textBaseline = 'middle'; g.textAlign = 'left'; const m = Math.min(W - 24, g.measureText(o.t).width), bw = m + 16, l = Math.max(4, Math.min(W - bw - 4, X + 12)), t = Y > 44 ? Y - 40 : Y + 14; g.beginPath(); if (g.roundRect) g.roundRect(l, t, bw, 28, 8); else g.rect(l, t, bw, 28); g.fillStyle = 'rgba(18,19,23,.94)'; g.fill(); g.lineWidth = 1.2; g.strokeStyle = o.c; g.stroke(); g.fillStyle = '#fff'; g.fillText(o.t, l + 8, t + 14.5, m);
}
function near(e, r) { const b = cv.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top; let k = -1, m = r * r; for (const [n, X, Y] of DOT) { const d = (X - x) ** 2 + (Y - y) ** 2; if (d < m) { m = d; k = n; } } return k; }
function draw() { cancelAnimationFrame(raf); raf = requestAnimationFrame(paint); }
function paint() {
  if (!im || !cur) return;
  const st = $('#lesStage'), W = st.clientWidth, H = st.clientHeight, dpr = Math.min(2, devicePixelRatio || 1), ph = phone(), any = names && LB.length, side = any && !ph ? Math.min(190, W * 0.2) : 0;
  if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  $('#lesNm').hidden = !any; $('#lesNm').classList.toggle('ph', ph); const HP = ph && any ? H - $('#lesNm').offsetHeight - 4 : H, s = Math.min((W - 2 * side) / im.width, HP / im.height) * V.z, w = im.width * s, h = im.height * s, x0 = (W - w) / 2 + V.x, y0 = (HP - h) / 2 + V.y;
  g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H); g.save(); g.beginPath(); g.rect(side, 0, W - 2 * side, H); g.clip(); g.imageSmoothingQuality = 'high'; g.drawImage(im, x0, y0, w, h);
  if (QA && names) for (const L of QA[0]) g.drawImage(QA[1], L.sx, L.sy, L.sw, L.sh, x0 + L.x * s, y0 + L.y * s, L.w * s, L.h * s);   // question slides keep their written answers
  LB.forEach((o, n) => { if (!vis(n) || !o.cv) return; const L = o.L; g.globalAlpha = hov >= 0 && hov !== n ? 0.18 : 1; if (!o.m) { g.shadowColor = 'rgba(0,0,0,.95)'; g.shadowBlur = 3 * dpr; } g.drawImage(o.cv, x0 + L.x * s, y0 + L.y * s, L.w * s, L.h * s); g.shadowBlur = 0; }); g.globalAlpha = 1;
  DOT = []; if (!names) { LB.forEach((o, n) => { const p = o.pts[0]; if (!p) return; const X = x0 + p[0] * w, Y = y0 + p[1] * h; if (X < 2 || Y < 2 || X > W - 2 || Y > HP - 2) return; DOT.push([n, X, Y]); if (n === hov) return; g.beginPath(); g.arc(X, Y, 4, 0, 7); g.fillStyle = o.c; g.fill(); g.lineWidth = 1.6; g.strokeStyle = 'rgba(0,0,0,.75)'; g.stroke(); }); const q = DOT.find(d => d[0] === hov); if (q) hint(q, x0, y0, s, W); }
  g.restore();
  const box = $('#lesNm'), B = [...box.children], sv = $('#lesLn');
  B.forEach((b, n) => { b.classList.toggle('off', !vis(n) && !LB[n].m); b.classList.toggle('on', solo === n || hov === n); });
  if (!any || ph) { sv.innerHTML = ''; B.forEach(b => { b.style.cssText = ''; }); return; }
  for (const b of B) b.style.maxWidth = `${side - 12}px`;
  // names on both sides, in the order of the structures from above downwards, joined to them by a line
  const A = LB.map((o, n) => { const P = o.pts.map(p => [x0 + p[0] * w, y0 + p[1] * h]).filter(p => p[0] > side && p[0] < W - side && p[1] > 0 && p[1] < H); if (!P.length) return { n, x: W / 2, y: H - 4, no: 1 }; let mx = 0; for (const p of P) mx += p[0]; return { n, P, x: mx / P.length }; });
  const G = [[], []]; for (const a of A) G[a.no ? (G[0].length > G[1].length ? 1 : 0) : a.x < W / 2 ? 0 : 1].push(a);
  if (Math.abs(G[0].length - G[1].length) > 2) { const [a, b] = G[0].length > G[1].length ? [0, 1] : [1, 0]; G[a].sort((p, q) => a ? p.x - q.x : q.x - p.x); while (G[a].length > G[b].length + 1) G[b].push(G[a].shift()); }
  const out = [];
  G.forEach((K, e) => {
    const ex = e ? W - side : side; for (const a of K) if (a.P) { let b = 1e9; for (const p of a.P) { const d2 = Math.abs(p[0] - ex); if (d2 < b) { b = d2; a.ax = p[0]; a.y = p[1]; } } }
    K.sort((a, b) => a.y - b.y); const hh = K.map(a => B[a.n].offsetHeight + 3), tot = hh.reduce((a, b) => a + b, 0); let y = 0; K.forEach((a, j) => { a.t = Math.max(y, a.y - hh[j] / 2); y = a.t + hh[j]; }); if (y > H) { let m = H; for (let j = K.length - 1; j >= 0; j--) { K[j].t = Math.min(K[j].t, m - hh[j]); m = K[j].t; } } if (tot > H) { let q = 0; K.forEach((a, j) => { a.t = q; q += H / K.length; }); }
    K.forEach((a, j) => { const b = B[a.n]; b.style.cssText = `top:${a.t.toFixed(1)}px;${e ? `left:${W - side + 8}px;` : `right:${W - side + 8}px;`}max-width:${side - 12}px`; b.classList.toggle('l', !e); if (a.P && line(a.n)) { const c = LB[a.n].c, f = hov >= 0 && hov !== a.n ? 0.15 : 1, my = a.t + (hh[j] - 3) / 2, d = `M${(e ? ex + 8 : ex - 8).toFixed(1)} ${my.toFixed(1)}L${a.ax.toFixed(1)} ${a.y.toFixed(1)}`; out.push(`<g opacity="${f}"><path d="${d}" stroke="#000" stroke-width="3" opacity=".55"/><path d="${d}" stroke="${c}" stroke-width="1.3"/><circle cx="${a.ax.toFixed(1)}" cy="${a.y.toFixed(1)}" r="${LB[a.n].L.at || LB[a.n].m ? 3.4 : 2.2}" fill="${c}" stroke="#000"/></g>`); } });
  });
  sv.setAttribute('viewBox', `0 0 ${W} ${H}`); sv.innerHTML = out.join('');
}
function zoom(f, mx, my) { const W = cv.clientWidth, H = cv.clientHeight, z = Math.max(1, Math.min(12, V.z * f)), r = z / V.z; mx ??= W / 2; my ??= H / 2; V.x = (mx - W / 2) * (1 - r) + V.x * r; V.y = (my - H / 2) * (1 - r) + V.y * r; V.z = z; if (z === 1) V.x = V.y = 0; draw(); }

export function close() { if (!cur) return; tr++; cur = null; im = null; document.body.classList.remove('lesson'); $('#lesView').hidden = true; hideMenu(); try { history.replaceState(null, '', location.pathname + location.search); } catch { /* framed page */ } dispatchEvent(new Event('resize')); }
export function lecLang() { if (cur) go(cur.l, cur.i, cur.k); }
async function fromHash() { const h = /^#lecture=(\w+)\.(\d+)$/.exec(location.hash); if (!h) return; await index(); const l = IDX.findIndex(x => String(x.k) === h[1]); if (l >= 0 && !(cur && cur.l === l && cur.i === h[2] - 1)) go(l, h[2] - 1); }

export function init() {
  cv = $('#lesCv'); g = cv.getContext('2d'); const fail = (e) => console.error(e);
  $('#lesOpen').onclick = () => menu().catch(fail); $('#lesPick').onclick = () => menu().catch(fail); $('#lesX').onclick = close;
  $('#lesPrev').onclick = () => step(-1); $('#lesNext').onclick = () => step(1); $('#lesTopic').onchange = (e) => go(cur.l, +e.target.value);
  $('#lesNames').onclick = () => { names = !names; keepNames(names); solo = hov = -1; $('#lesNames').classList.toggle('on', names); draw(); };
  $('#lesFacts').onclick = () => { card = !card; paintCard(); };
  $('#lesStrip').onclick = (e) => { const k = e.target.dataset?.k; if (k) show(+k); };
  $('#lesMenu').onclick = (e) => { const b = e.target.closest('button'); if (e.target.id === 'lesMenu' || b?.id === 'lesMenuX') return hideMenu(); if (b?.dataset.to) return $('#lesS' + b.dataset.to).scrollIntoView({ block: 'start', behavior: 'smooth' }); if (b?.dataset.go) { const [l, i] = b.dataset.go.split('|'); go(+l, +i).catch(fail); } };
  const nm = $('#lesNm'); nm.onclick = (e) => { const n = e.target.closest('button')?.dataset.n; if (n === undefined) return; solo = solo === +n ? -1 : +n; hov = -1; draw(); };
  nm.onpointerover = (e) => { const n = e.target.closest('button')?.dataset.n; if (n !== undefined && e.pointerType === 'mouse' && hov !== +n) { hov = +n; draw(); } }; nm.onpointerleave = () => { if (hov >= 0) { hov = -1; draw(); } };
  $('#lesZin').onclick = () => zoom(1.4); $('#lesZout').onclick = () => zoom(1 / 1.4);
  const P = new Map(); let pd = 0;
  cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); P.set(e.pointerId, [e.clientX, e.clientY]); pd = 0; });
  cv.addEventListener('pointermove', (e) => { const a = P.get(e.pointerId); if (!a) return; if (P.size === 1 && V.z > 1) { V.x += e.clientX - a[0]; V.y += e.clientY - a[1]; draw(); } P.set(e.pointerId, [e.clientX, e.clientY]); if (P.size === 2) { const [p, q] = [...P.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]), r = cv.getBoundingClientRect(); if (pd) zoom(d / pd, (p[0] + q[0]) / 2 - r.left, (p[1] + q[1]) / 2 - r.top); pd = d; } });
  cv.addEventListener('pointermove', (e) => { if (names || P.size) return; const k = near(e, 20); cv.style.cursor = k >= 0 ? 'pointer' : ''; if (k !== hov) { hov = k; draw(); } });
  cv.addEventListener('pointerleave', () => { if (!names && hov >= 0 && !P.size) { hov = -1; draw(); } });
  let dn0 = null; cv.addEventListener('pointerdown', (e) => { dn0 = [e.clientX, e.clientY]; });
  const up = (e) => { if (!names && e.type === 'pointerup' && dn0 && Math.hypot(e.clientX - dn0[0], e.clientY - dn0[1]) < 6) { hov = near(e, 28); draw(); } P.delete(e.pointerId); pd = 0; }; cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('wheel', (e) => { e.preventDefault(); const r = cv.getBoundingClientRect(); zoom(Math.exp(-e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
  cv.addEventListener('dblclick', () => { V = { z: 1, x: 0, y: 0 }; draw(); });
  new ResizeObserver(draw).observe($('#lesStage'));
  document.addEventListener('keydown', (e) => { if (!cur || e.target.matches('input,select')) return; const f = (d) => { e.stopImmediatePropagation(); const k = cur.k + d; k >= 0 && k < cur.q.im.length ? show(k) : step(d); }; if (e.key === 'ArrowRight') f(1); else if (e.key === 'ArrowLeft') f(-1); else if (e.key === 'Escape') { e.stopImmediatePropagation(); $('#lesMenu').hidden ? close() : hideMenu(); } }, true);
  addEventListener('hashchange', () => fromHash().catch(fail)); fromHash().catch(fail);
}
