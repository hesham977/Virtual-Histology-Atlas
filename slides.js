/* Virtual microscope: whole human slides with a known scale. Overview pictures are in data-wsi/; the full slides stay in the public archive of the
   NCI Imaging Data Commons (GTEx Project, CC BY 4.0) and only the tiles in view are read from there. Viewer: OpenSeadragon (BSD-3-Clause, vendor/). Address: #slide=liver or #slide=liver.2 */
import { w, fill } from './words2.js?v=ui58';
import { ar } from './terms.js?v=ui58';
import { lang } from './i18n.js?v=ui58';
const A = () => lang() === 'ar';

const V = 'ui58', $ = (s) => document.querySelector(s), HOSTS = ['https://storage.googleapis.com/idc-open-data/', 'https://idc-open-data.s3.amazonaws.com/'];
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
let D = null, vw = null, cur = null, host = 0, okTiles = 0, bad = 0, tool = false, mp = [], card = innerWidth > 760, OS = null;
export const slides = async () => (D ??= await (await fetch(`data-wsi/index.json?v=${V}`)).json()).slides;
const namesAll = () => { try { return localStorage.getItem('atlas.names') === 'all'; } catch { return false; } };
export const lib = () => OS ??= new Promise((ok, no) => { const s = document.createElement('script'); s.src = `vendor/openseadragon.min.js?v=${V}`; s.onload = () => { window.OpenSeadragon.console = { ...console, error: (...a) => /closed$/.test(String(a.at(-1))) || console.error(...a) }; ok(window.OpenSeadragon); }; s.onerror = no; document.head.append(s); });

/* tables of the tile positions: 16-bit lengths, one level after the other */
async function table(s) {
  if (s.off) return; const r = await fetch(`data-wsi/${s.id}.idx.gz?v=${V}`), b = await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), a = new Uint16Array(b); let p = 0;
  s.off = s.lv.map(l => { const o = new Float64Array(l.n + 1); for (let i = 0; i < l.n; i++) o[i + 1] = o[i] + a[p++] * 2; return o; });
}
/* eight tiles at a time, the coarse ones first, then the newest; the tiles of a slide that was closed are dropped */
const wait = new Set(), busy = new Set(), next = () => { while (busy.size < 8 && wait.size) { let j = null; for (const x of wait) if (!j || x.l <= j.l) j = x; wait.delete(j); busy.add(j); j.go().finally(() => { busy.delete(j); next(); }); } };
const drop = () => { for (const j of wait) j.c.fail('closed'); wait.clear(); for (const j of busy) j.ac.abort(); };
/* level 0 is the overview kept on this site, one picture for the whole slide; the levels of the archive follow. Without the archive the overview remains */
async function source(O, s) {
  s.blob ||= await (await fetch(`data-wsi/${s.id}.webp?v=${V}`)).blob(); const pic = () => createImageBitmap(s.blob), o = await pic(), ow = o.width, oh = o.height; o.close();
  const T = D.tile, L = s.off ? [{ w: ow, h: oh }, ...[...s.lv].reverse()] : [{ w: ow, h: oh }], off = s.off ? [0, ...[...s.off].reverse()] : [];                        // the smallest first
  const ts = new O.TileSource({ width: s.w, height: s.h, tileSize: T, tileOverlap: 0, minLevel: 0, maxLevel: L.length - 1 });
  ts.getLevelScale = (l) => L[l].w / s.w;
  const at = ts.getTileAtPoint.bind(ts), bo = ts.getTileBounds.bind(ts); ts.getTileAtPoint = (l, p) => l ? at(l, p) : new O.Point(0, 0); ts.getTileBounds = (l, x, y, src) => l ? bo(l, x, y, src) : src ? new O.Rect(0, 0, ow, oh) : new O.Rect(0, 0, 1, s.h / s.w);
  ts.getNumTiles = (l) => !l ? new O.Point(1, 1) : new O.Point(Math.ceil(L[l].w / T), Math.ceil(L[l].h / T));
  ts.getTileUrl = (l, x, y) => `${s.id}/${l}/${x}/${y}`; ts.hasTransparency = () => false;
  ts.downloadTileStart = (c) => { if (c.src.split('/')[1] === '0') { pic().then(b => c.finish(b, null, 'imageBitmap'), e => c.fail(String(e))); return; } const j = { c, l: +c.src.split('/')[1], ac: new AbortController() }; c.userData.j = j; j.go = () => tile(c, j.ac); wait.add(j); next(); };
  const tile = async (c, ac) => {
    const [, l, x, y] = c.src.split('/').map(Number), lv = L[l], n = y * Math.ceil(lv.w / T) + x, a = lv.s + off[l][n] + 8, e = lv.s + off[l][n + 1] - 1;
    for (let k = 0; k < 2; k++) try {
      const h = (host + k) % 2, r = await fetch(HOSTS[h] + lv.k, { headers: { Range: `bytes=${a}-${e}` }, signal: ac.signal, cache: 'no-store' }); if (r.status !== 206) throw new Error(r.status);
      const im = await createImageBitmap(new Blob([await r.arrayBuffer()], { type: 'image/jpeg' }), 0, 0, Math.min(T, lv.w - x * T), Math.min(T, lv.h - y * T));
      host = h; okTiles++; $('#wsOff').hidden = true; c.finish(im, null, 'imageBitmap'); return;
    } catch (err) { if (ac.signal.aborted) { c.fail('closed'); return; } if (k) { if (++bad > 3 && !okTiles) $('#wsOff').hidden = false; c.fail(String(err)); } }
  };
  ts.downloadTileAbort = (c) => { const j = c.userData.j; if (j) { wait.delete(j); j.ac.abort(); } };
  return ts;
}

function shell() {
  if ($('#wsView')) return;
  const v = document.createElement('section'); v.id = 'wsView'; v.hidden = true;
  v.innerHTML = `<div id="wsBar" class="vb"><button id="wsBox" data-w="bx_back"></button><select id="wsSel" aria-label="${w('ws')}"></select><span id="wsMag" dir="ltr"></span><span class="vg" id="wsObj">${[2, 5, 10, 20, 40].map(m => `<button data-m="${m}" dir="ltr">${m}×</button>`).join('')}</span><button id="wsAll" data-w="whole"></button><button id="wsNames" data-w="names" aria-pressed="false"></button><button id="wsMeas" data-w="measure" aria-pressed="false"></button><button id="wsInfo" aria-pressed="false" data-w="ws_struct"></button><button id="wsFull" data-w="full"></button><button id="wsX" class="x" data-wt="close">×</button></div>
    <div id="wsMain"><div id="wsOsd"></div><div id="wsScale" aria-hidden="true"><i></i><b></b></div><div id="wsOff" role="status" hidden><span data-w="ws_off"></span> <button id="wsTry" class="lk" data-w="again"></button></div><div id="wsM" role="status" hidden></div><svg id="wsLine" aria-hidden="true"></svg></div><aside id="wsCard"></aside>`;
  document.body.append(v); fill(v);
  $('#wsX').onclick = close; $('#wsBox').onclick = () => { close(); import('./slidebox.js?v=ui58').then(m => m.slidebox()); }; $('#wsAll').onclick = () => vw?.viewport.goHome();
  $('#wsTry').onclick = () => { const s = cur; open(s.id); };
  $('#wsObj').onclick = (e) => { const m = +e.target.dataset?.m; if (m) mag(m); };
  $('#wsNames').onclick = () => { const on = !namesAll(); try { localStorage.setItem('atlas.names', on ? 'all' : 'hover'); } catch { /* storage blocked */ } marks(); };
  $('#wsInfo').onclick = () => { card = !card; $('#wsCard').hidden = !card; $('#wsInfo').setAttribute('aria-pressed', card); };
  $('#wsMeas').onclick = () => { tool = !tool; mp = []; $('#wsMeas').setAttribute('aria-pressed', tool); $('#wsM').hidden = !tool; $('#wsM').textContent = w('measure_h'); line(); };
  $('#wsFull').onclick = () => { if (document.fullscreenElement) document.exitFullscreen(); else v.requestFullscreen?.().catch(() => {}); };
  $('#wsSel').onchange = (e) => open(e.target.value);
  document.addEventListener('keydown', (e) => { if (v.hidden || e.target.matches('select,input')) return; if (e.key === 'Escape' && !document.fullscreenElement) { e.stopImmediatePropagation(); close(); } }, true);
  addEventListener('atlaslang', () => { if (!v.hidden) { list(); info(); marks(); } });
}
/* the scanner writes 0.494 µm for one pixel at 20×; the read-out compares the screen with that */
const MAG20 = 0.494; const width = () => vw.viewport.getContainerSize().x, vp = (x, y) => new window.OpenSeadragon.Point(x / cur.w, y / cur.w), mag = (m, at) => vw.viewport.zoomTo(cur.w * cur.mpp / (20 * MAG20 / m * width()), null, !!at);   // the slide is one unit wide
const perPx = () => cur.w * cur.mpp / (vw.viewport.getZoom(true) * width());       // µm in one screen pixel
export const nice = (u) => { const p = 10 ** Math.floor(Math.log10(u)); return [5, 2, 1].map(k => k * p).find(k => k <= u); };
export const um = (x) => x >= 1000 ? `${+(x / 1000).toPrecision(3)} mm` : `${+x.toPrecision(3)} µm`;
function ruler() {
  if (!vw || !cur || !vw.world.getItemCount()) return; const u = perPx(), n = nice(u * 150), m = 20 * MAG20 / u, r = $('#wsScale'); r.firstChild.style.width = `${n / u}px`; r.lastChild.textContent = um(n);
  $('#wsMag').textContent = `${m < 1 ? m.toFixed(1) : m < 9.5 ? +m.toFixed(1) : Math.round(m)}×${m > 21 ? ` · ${w('digital')}` : ''}`;
  for (const b of $('#wsObj').children) b.classList.toggle('on', Math.abs(Math.log(m / b.dataset.m)) < 0.06); line();
}
function line() {
  const s = $('#wsLine'); if (!tool || !mp.length || !vw) { s.innerHTML = ''; return; }
  const q = mp.map(p => vw.viewport.viewportToViewerElementCoordinates(vp(...p)));
  s.innerHTML = q.map(p => `<circle cx="${p.x}" cy="${p.y}" r="5"/>`).join('') + (q[1] ? `<path d="M${q[0].x} ${q[0].y}L${q[1].x} ${q[1].y}"/>` : '');
  $('#wsM').textContent = mp[1] ? um(Math.hypot(mp[0][0] - mp[1][0], mp[0][1] - mp[1][1]) * cur.mpp) : w('measure_h');
}
function marks() {
  const all = namesAll(); $('#wsNames').setAttribute('aria-pressed', all); $('#wsView').classList.toggle('allNames', all);
  if (!vw || !vw.world.getItemCount()) return; vw.clearOverlays(); const O = window.OpenSeadragon;
  cur.pts.forEach((p, k) => {
    const b = document.createElement('button'); b.className = 'wsP'; b.dataset.k = k; b.setAttribute('aria-label', p[2]); b.innerHTML = `<span>${esc(p[2])}${ar(p[2], '<em>', '</em>')}</span>`;
    vw.addOverlay({ element: b, location: vp(p[0], p[1]), placement: O.Placement.CENTER, checkResize: false });
    new O.MouseTracker({ element: b, clickHandler: () => fly(k), scrollHandler: (e) => { vw.viewport.zoomBy(1.2 ** e.scroll, vp(p[0], p[1])); return false; } });
    b.onkeydown = (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fly(k); } };
  });
}
export function fly(k, m = 10, at = false) {
  const p = cur.pts[k]; if (!p) return; const v = vw.viewport; v.panTo(vp(p[0], p[1]), at); mag(m, at); mark(k);
  try { history.replaceState(null, '', `#slide=${cur.id}.${k + 1}`); } catch { /* framed page */ }
}
function mark(k) { for (const b of document.querySelectorAll('#wsCard li button')) b.classList.toggle('on', +b.dataset.k === k); for (const b of document.querySelectorAll('.wsP')) b.classList.toggle('on', +b.dataset.k === k); }
function list() { const G = {}; for (const s of D.slides) (G[s.ch] ||= []).push(s); $('#wsSel').innerHTML = Object.entries(G).map(([c, L]) => `<optgroup label="${esc(chapterName(c))}">${L.map(s => `<option value="${s.id}" ${cur && s.id === cur.id ? 'selected' : ''}>${esc(A() ? `${s.na} · ${s.name}` : s.name)}</option>`).join('')}</optgroup>`).join(''); }
const chapterName = (c) => { const s = c.split('_').slice(1).join(' '); return s[0].toUpperCase() + s.slice(1) + (ar(s) ? ` · ${ar(s)}` : ''); };
function info() {
  const s = cur, age = parseInt(s.age, 10), sex = { M: '♂', F: '♀' }[s.sex] || '';
  $('#wsCard').innerHTML = `<h2>${A() ? `${esc(s.na)} <small dir="ltr">${esc(s.name)}</small>` : esc(s.name)}</h2><p>${esc(A() ? s.xa : s.text)}</p><dl class="mt"><dt>${w('x_species')}</dt><dd>${w('human')}</dd><dt>${w('x_stain')}</dt><dd>H&amp;E</dd><dt>${w('x_mag')}</dt><dd dir="ltr">20×</dd><dt>${w('x_scale')}</dt><dd dir="ltr">${s.mpp.toFixed(3)} µm/px</dd><dt>${w('x_donor')}</dt><dd>${Math.floor(age / 10) * 10}–${Math.floor(age / 10) * 10 + 9} ${sex}</dd></dl>
    <h3>${w('ws_struct')}</h3><ol>${s.pts.map((p, k) => `<li><button data-k="${k}">${esc(p[2])}${ar(p[2], '<em>', '</em>')}</button></li>`).join('')}</ol>
    <button class="lk" data-ch="${s.ch}">${w('pics')}</button><small>GTEx Project (${esc(s.gtex)}); <a href="https://doi.org/10.5281/zenodo.11099099" target="_blank" rel="noopener">NCI Imaging Data Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a></small>`;
  $('#wsCard').onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.k) fly(+b.dataset.k); else if (b.dataset.ch) { close(); location.hash = `#chapter=${b.dataset.ch}`; } };
}
let run = 0;
export async function open(id, k, m) {
  const my = ++run, L = await slides(); shell(); cur = L.find(s => s.id === id) || L[0]; tool = false; mp = []; $('#wsMeas').setAttribute('aria-pressed', false); $('#wsM').hidden = true; okTiles = bad = 0; $('#wsOff').hidden = true;
  document.body.classList.add('lesson'); $('#wsView').hidden = false; list(); info(); $('#wsCard').hidden = !card; $('#wsInfo').setAttribute('aria-pressed', card);
  if (!(k >= 0)) try { history.replaceState(null, '', `#slide=${cur.id}`); } catch { /* framed page */ }
  const O = await lib(); if (my !== run) return;
  if (!vw) {
    vw = O({ element: $('#wsOsd'), drawer: 'canvas', showNavigationControl: false, showNavigator: true, navigatorPosition: 'TOP_RIGHT', navigatorSizeRatio: 0.16, visibilityRatio: 0.4, maxZoomPixelRatio: 3, imageLoaderLimit: 0, timeout: 120000, maxImageCacheCount: 600, animationTime: 0.7, gestureSettingsMouse: { clickToZoom: false, dblClickToZoom: true }, crossOriginPolicy: false });
    vw.addHandler('update-viewport', ruler); vw.addHandler('resize', () => setTimeout(ruler, 50));
    vw.addHandler('canvas-click', (e) => { if (!tool || !e.quick) return; const p = vw.viewport.viewerElementToViewportCoordinates(e.position); if (mp.length > 1) mp = []; mp.push([p.x * cur.w, p.y * cur.w]); line(); });
  }
  drop(); vw.close(); const s = cur;
  await table(s).catch((e) => { console.warn(e.message); $('#wsOff').hidden = false; }); const src = await source(O, s); if (my !== run) return;
  vw.addOnceHandler('open', () => { if (my !== run) return; marks(); ruler(); if (k >= 0) fly(k, m, true); dispatchEvent(new CustomEvent('atlasseen', { detail: ['slide', s.id] })); });
  vw.open({ tileSource: src });
}
export function close() { run++; drop(); $('#wsView').hidden = true; if (!document.querySelector('#lesView:not([hidden]),#cmpView:not([hidden]),#boxView:not([hidden])')) document.body.classList.remove('lesson'); if (document.fullscreenElement) document.exitFullscreen(); try { if (/^#slide/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); } catch { /* framed page */ } }
const hash = () => { const m = /^#slide=(\w+)(?:\.(\d+))?$/.exec(location.hash); if (m && !/^m\d+$/.test(m[1])) open(m[1], m[2] ? m[2] - 1 : undefined).catch(console.error); };
addEventListener('hashchange', hash); hash();
