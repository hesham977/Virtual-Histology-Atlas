/* Normal and pathology: each picture of a disease beside the normal tissue of the atlas, with the differences and a test.
   Texts, comparisons and named points: original, written for this atlas (data-patho/). Pictures: open licences, credit under each one. */
import { t } from './i18n.js?v=ui51';

const $ = (s) => document.querySelector(s), VER = 'p1', DIR = 'data-patho/', HV = 'h24', JV = 'ui48', HD = 'data-histo/';
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const J = {}, json = (u) => J[u] ||= fetch(u).then(r => { if (!r.ok) throw new Error(`${u}: ${r.status}`); return r.json(); }).catch(e => { delete J[u]; throw e; });
const pic = (u) => new Promise((ok, no) => { const m = new Image(); m.onload = () => ok(m); m.onerror = () => no(new Error(u)); m.src = u; });
/* names stay hidden until the pointer touches a structure; the choice of the reader is kept and is shared by the four atlases */
const allNames = () => { try { return localStorage.getItem('atlas.names') === 'all'; } catch { return false; } }, keepNames = (on) => { try { localStorage.setItem('atlas.names', on ? 'all' : 'hover'); } catch { /* storage blocked */ } };
let D = null, cur = -1, names = allNames(), test = false, sc = [0, 0], tr = 0, N = null, on = new Set(), root = null, order = [];

function build() {
  root = document.createElement('section'); root.id = 'pv'; root.hidden = true; document.body.appendChild(root);
  root.innerHTML = `<div id="pvBar"><button id="pvAll" class="icon" aria-label="All"><svg viewBox="0 0 24 24"><path d="M4 5h6v6H4zM14 5h6v6h-6zM4 15h6v6H4zM14 15h6v6h-6z"/></svg></button><div id="pvT"></div>
    <button id="pvNm"></button><button id="pvQz"></button><span id="pvPos"></span><button id="pvP" class="icon" aria-label="Previous"><svg viewBox="0 0 24 24"><path d="m15 6-6 6 6 6"/></svg></button><button id="pvN" class="icon" aria-label="Next"><svg viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></svg></button><button id="pvX" class="icon" aria-label="Close">×</button></div>
    <div id="pvG"></div>
    <div id="pvB"><figure id="pvL"><figcaption></figcaption><div class="pw"><canvas></canvas></div><div class="pc"></div></figure><figure id="pvR"><figcaption></figcaption><div class="pw"><div class="pi"><img alt=""><div class="pd"></div></div></div><div class="pc"></div></figure><div id="pvTx"></div></div>`;
  $('#pvAll').onclick = grid; $('#pvX').onclick = close; $('#pvP').onclick = () => step(-1); $('#pvN').onclick = () => step(1);
  $('#pvNm').onclick = () => { names = !names; keepNames(names); on.clear(); bar(); paint(); };
  $('#pvQz').onclick = () => { test = !test; sc = [0, 0]; if (test) { order = D.items.map((_, i) => i).sort(() => Math.random() - 0.5); show(order[0]); } else show(cur < 0 ? 0 : cur); };
  for (const f of ['#pvL', '#pvR']) $(f + ' .pw').onclick = () => { $('#pvB').classList.toggle(f === '#pvL' ? 'bigL' : 'bigR'); $('#pvB').classList.remove(f === '#pvL' ? 'bigR' : 'bigL'); size(); };
  new ResizeObserver(size).observe($('#pvB'));
  document.addEventListener('keydown', (e) => { if (root.hidden || e.target.matches('input,textarea,select')) return; if (e.key === 'Escape') { e.stopImmediatePropagation(); if ($('#pvG').hidden) grid(); else close(); } else if (e.key === 'ArrowRight') { e.stopImmediatePropagation(); step(1); } else if (e.key === 'ArrowLeft') { e.stopImmediatePropagation(); step(-1); } }, true);
}
export async function open(i) {
  if (!root) build();
  root.hidden = false; $('#goPt').classList.add('on'); document.body.classList.add('lesson');
  D ||= await json(`${DIR}index.json?v=${VER}`);
  if (i >= 0) show(i); else grid();
}
export function close() { if (!root) return; root.hidden = true; test = false; cur = -1; $('#goPt').classList.remove('on'); document.body.classList.remove('lesson'); }
export const isOpen = () => !!root && !root.hidden;
export function pathoLang() { if (!isOpen()) return; if (cur < 0) grid(); else show(cur); }
function step(d) {
  if (cur < 0) return;
  if (test) { const k = order.indexOf(cur); show(order[(k + d + order.length) % order.length]); } else show((cur + d + D.items.length) % D.items.length);
}
function bar() {
  $('#pvNm').textContent = t('rad_names'); $('#pvQz').textContent = t('h_test'); $('#pvNm').classList.toggle('on', names); $('#pvQz').classList.toggle('on', test);
  for (const s of ['#pvNm', '#pvP', '#pvN', '#pvPos']) $(s).hidden = cur < 0; $('#pvAll').hidden = cur < 0;
}
function grid() {
  cur = -1; test = false; tr++; bar(); $('#pvT').innerHTML = `<b>${esc(t('p_title'))}</b><small>${esc(t('p_sub', D.items.length))}</small>`;
  const g = $('#pvG'); g.hidden = false; $('#pvB').hidden = true; g.innerHTML = '';
  let last = '', box = null;
  D.items.forEach((x, i) => {
    if (x.s !== last) { last = x.s; g.insertAdjacentHTML('beforeend', `<h3>${esc(t('qs_' + x.s))}</h3>`); box = document.createElement('div'); box.className = 'hGrid'; g.appendChild(box); }
    const b = document.createElement('button'); b.className = 'hTile';
    b.innerHTML = `<i style="background-image:url(${DIR}thumb.webp?v=${VER});background-position:-${i % 10 * 168}px -${Math.floor(i / 10) * 112}px"></i><span>${esc(x.t)}</span>`;
    b.onclick = () => show(i); box.appendChild(b);
  });
}
async function show(i) {
  const my = ++tr, x = D.items[i]; cur = i; on.clear(); N = null; bar();
  $('#pvG').hidden = true; $('#pvB').hidden = false; $('#pvB').classList.remove('bigL', 'bigR');
  $('#pvPos').textContent = test ? `${sc[0]} / ${sc[1]}` : `${i + 1} / ${D.items.length}`;
  $('#pvT').innerHTML = `<small>${esc(t('p_title'))} › ${esc(t('qs_' + x.s))}</small><b>${test ? esc(t('p_diag')) : esc(x.t)}</b>`;
  $('#pvL figcaption').textContent = t('p_norm'); $('#pvR figcaption').textContent = t('p_path');
  if (test) quiz(x); else facts(x);
  cred(x, test);
  $('#pvR img').src = `${DIR}img/${x.id}.webp?v=${VER}`; root.style.setProperty('--ar', x.w / x.h);
  $('#pvR .pd').innerHTML = x.pts.map(p => `<span class="${p[1] > 600 ? 'l' : ''}" style="left:${p[1] / 10}%;top:${p[2] / 10}%"><i></i><b>${esc(p[0])}</b></span>`).join('');
  const c0 = $('#pvL canvas'); c0.width = c0.height = 1; $('#pvL .pc').innerHTML = '';
  size();
  const it = (await json(`${HD}${x.n[0]}.json?v=${JV}`)).items[x.n[1]]; if (my !== tr) return;
  const [a, s] = await Promise.all([pic(`${HD}img/${it.id}.webp?v=${HV}`), it.labels.length ? pic(`${HD}lab/${it.id}.webp?v=${HV}`) : null]); if (my !== tr) return;
  N = { it, a, s };
  const cr = `${it.by || (it.src === 'vcu' ? 'Digital Histology, Virginia Commonwealth University (Pakurar & Bigbee)' : 'University of Michigan')} · <a href="${esc(it.lu || 'https://creativecommons.org/licenses/by-nc-sa/4.0/')}" target="_blank" rel="noopener">${esc(it.lic || 'CC BY-NC-SA 4.0')}</a> · `;
  $('#pvL .pc').innerHTML = `<div class="ch">${it.labels.map((L, k) => L.m ? '' : `<button data-k="${k}">${esc(L.t)}</button>`).join('')}</div><small>${cr}<a href="${esc(it.link)}" target="_blank" rel="noopener">${esc(t('h_source'))}</a></small>`;
  for (const b of $('#pvL .ch').children) b.onclick = () => { const k = +b.dataset.k; if (names) { names = false; bar(); } on.has(k) ? on.delete(k) : on.add(k); paint(); };
  size();
}
// the picture page names the disease, so in the test the full credit comes with the answer
function cred(x, hide) { $('#pvR .pc').innerHTML = `<small>${hide ? '' : `${esc(x.by)} · `}${x.lu ? `<a href="${esc(x.lu)}" target="_blank" rel="noopener">${esc(x.lic)}</a>` : esc(x.lic)}${x.mod ? `, ${esc(t('h_adapted'))}` : ''}${hide ? '' : ` · <a href="${esc(x.link)}" target="_blank" rel="noopener">${esc(t('h_source'))}</a>`}</small>`; }
function facts(x) { $('#pvTx').innerHTML = `<p><b>${esc(t('p_norm'))}</b> ${esc(x.a)}</p><div><b>${esc(t('p_diff'))}</b><ul>${x.d.map(q => `<li>${esc(q)}</li>`).join('')}</ul></div>`; }
function quiz(x) {
  const o = D.items.filter(y => y.t !== x.t && y.g !== x.g); const same = o.filter(y => y.s === x.s || y.r === x.r), pick = (a, n) => { a = a.slice(); const r = []; while (r.length < n && a.length) r.push(a.splice(Math.floor(Math.random() * a.length), 1)[0].t); return r; };
  let w = pick(same, 3); if (w.length < 3) w = w.concat(pick(o.filter(y => !w.includes(y.t)), 3 - w.length));
  const T = $('#pvTx'); T.innerHTML = `<div class="qz"></div>`;
  for (const n of [x.t, ...w].sort(() => Math.random() - 0.5)) {
    const b = document.createElement('button'); b.textContent = n; T.firstChild.appendChild(b);
    b.onclick = () => {
      sc[1]++; const ok = n === x.t; if (ok) sc[0]++;
      cred(x); facts(x); $('#pvTx').insertAdjacentHTML('afterbegin', `<p class="${ok ? 'ok' : 'no'}"><b>${ok ? esc(t('correct')) : esc(t('qb_wrong', x.t))}</b></p>`);
      const nx = document.createElement('button'); nx.className = 'gold'; nx.textContent = t('next'); nx.onclick = () => step(1); $('#pvTx').appendChild(nx);
      $('#pvT b').textContent = x.t; $('#pvPos').textContent = `${sc[0]} / ${sc[1]}`; $('#pvR .pd').classList.remove('hide');
    };
  }
  $('#pvR .pd').classList.add('hide');
}
function size() {
  if (!root || cur < 0) return; if (!test) $('#pvR .pd').classList.remove('hide');
  const w = $('#pvR .pw'), x = D.items[cur], W = w.clientWidth, H = w.clientHeight, k = Math.min(W / x.w, H / x.h), p = $('#pvR .pi'); p.style.width = `${Math.floor(x.w * k)}px`; p.style.height = `${Math.floor(x.h * k)}px`;
  tidy(x, Math.floor(x.w * k), Math.floor(x.h * k), W);
  paint();
}
// names beside their points: the first free place on either side, a little higher or lower if needed
function tidy(x, w, h, W) {
  const put = [], over = (a) => put.some(b => a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1]), m = (W - w) / 2, E = [...$('#pvR .pd').children];
  E.forEach((e, k) => { const X = x.pts[k][1] / 1000 * w, Y = x.pts[k][2] / 1000 * h; put.push([X - 6, Y - 6, X + 6, Y + 6]); });
  E.forEach((e, k) => {
    const b = e.lastChild, bw = b.offsetWidth || 90, bh = 23, X = x.pts[k][1] / 1000 * w, Y = x.pts[k][2] / 1000 * h; let best = null;
    for (const dy of [0, -17, 17, -34, 34]) for (const l of x.pts[k][1] > 600 ? [1, 0] : [0, 1]) {
      if (best) continue; const u = l ? X - 9 - bw : X + 9, v = Y - 11 + dy, r = [u, v, u + bw, v + bh]; if (u < -m || u + bw > w + m || v < 0 || v + bh > h || over(r)) continue; best = [l, dy]; put.push(r);
    }
    best ||= [x.pts[k][1] > 600 ? 1 : 0, 0]; e.classList.toggle('l', !!best[0]); b.style.top = `${best[1] - 11}px`;
  });
}
function paint() {
  if (!root || cur < 0) return; $('#pvR .pd').classList.toggle('off', !names);
  if (!N) return; const w = $('#pvL .pw'), c = $('#pvL canvas'), d = Math.min(2, devicePixelRatio || 1), W = w.clientWidth, H = w.clientHeight; if (!W || !H) return;
  const s = Math.min(W / N.a.width, H / N.a.height), cw = Math.floor(N.a.width * s), ch = Math.floor(N.a.height * s); c.width = cw * d; c.height = ch * d; c.style.width = `${cw}px`; c.style.height = `${ch}px`;
  const g = c.getContext('2d'), q = s * d; g.imageSmoothingQuality = 'high'; g.drawImage(N.a, 0, 0, c.width, c.height);
  N.it.labels.forEach((L, k) => { if (N.s && on.has(k)) g.drawImage(N.s, L.sx, L.sy, L.sw, L.sh, L.x * q, L.y * q, L.w * q, L.h * q); });
  g.font = `650 ${12 * d}px Inter,system-ui,sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 4 * d;
  N.it.labels.forEach((L, k) => { if (!on.has(k) || !L.p) return; const h = g.measureText(L.t).width / 2 + 4 * d, X = Math.max(h, Math.min(c.width - h, L.p[0] * q)), Y = L.p[1] * q; g.strokeStyle = 'rgba(255,255,255,.95)'; g.strokeText(L.t, X, Y); g.fillStyle = '#10131c'; g.fillText(L.t, X, Y); });
  for (const b of $('#pvL .ch')?.children || []) b.classList.toggle('on', on.has(+b.dataset.k));
}
$('#goPt').onclick = () => isOpen() ? close() : open();
for (const id of ['#goHome', '#lesOpen', '#goEm', '#goLm', '#goSt', '#goPr', '#goQb', '#goCs']) $(id)?.addEventListener('click', () => { if (isOpen()) close(); }, true);
