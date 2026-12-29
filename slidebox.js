/* Slide box: every whole slide of the virtual microscope in one place. 43 human slides (GTEx) open in our own viewer (slides.js). The slides of the
   University of Michigan (CC BY-NC-SA 4.0) open at once as a reduced copy (Virtual-Histology-Atlas-2, data-wsi/um/); Full zoom shows the original live from
   its server, in its own viewer inside a frame. Slides lent by other universities have no copy and are always shown live.
   Addresses: #slides, #slides=organs_eye, #slide=m150 */
import { w, fill } from './words2.js?v=ui58';
import { ar } from './terms.js?v=ui58';
import { lang } from './i18n.js?v=ui58';
import * as own from './slides.js?v=ui58';
import { fast } from './store.js?v=ui58';
const $ = (s) => document.querySelector(s), A = () => lang() === 'ar', V = 'ui58', esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const ORD = ['cells_structures', 'tissues_epithelium', 'tissues_connective', 'tissues_muscle', 'tissues_nervous', 'organs_cardiovascular', 'organs_lymphoid', 'organs_skin', 'organs_respiratory', 'organs_digestive', 'organs_urinary', 'organs_endocrine', 'organs_reproductive', 'organs_eye', 'organs_ear'];
let ALL = null, base = '', cur = null, flt = 'all', q = '', chap = '';
export async function load() {
  if (ALL) return ALL; const [G, M] = await Promise.all([own.slides(), fetch(`data-wsi/michigan.json?v=${V}`).then(r => r.json())]); base = M.base;
  const L = [...G.map((s, k) => ({ id: s.id, n: s.name, a: s.na, c: s.ch, q: k, st: 'H&E', sp: 'Human', s: s.text, g: 1 })), ...M.slides];
  return ALL = L.sort((a, b) => ORD.indexOf(a.c) - ORD.indexOf(b.c) || (b.g || 0) - (a.g || 0) || (a.em || 0) - (b.em || 0) || a.n.localeCompare(b.n));
}
const cname = (c) => { const s = c.split('_').slice(1).join(' '); return s[0].toUpperCase() + s.slice(1) + (ar(s) ? ` · ${ar(s)}` : ''); };
const F = { all: () => true, g: (s) => s.g, he: (s) => s.st === 'H&E', sp: (s) => s.st && s.st !== 'H&E', em: (s) => s.em };
const LINKS = [['Histology Guide', 'https://histologyguide.com/slidebox/slidebox.html'], ['Virtuelle Mikroskopie Homburg', 'https://mikroskopie-uds.de/'], ['Loyola University Chicago (LUMEN)', 'https://zoomify.luc.edu/'], ['Indiana University', 'https://vmicro.iusm.iu.edu/virtual_h/hist_toc.htm'], ['The Open University', 'https://learn5.open.ac.uk/course/format/sciencelab/section.php?name=histology_microscope'], ['University of British Columbia', 'https://cps.med.ubc.ca/virtual-histology/'], ['Allen Institute: brain atlases', 'https://brain-map.org/atlases/anatomy'], ['HuBMAP', 'https://portal.hubmapconsortium.org/'], ['Virtual Microscopy Database', 'https://www.virtualmicroscopydatabase.org/']];
const put = (h) => { try { history.replaceState(null, '', h || location.pathname + location.search); } catch { /* framed page */ } };
const thumb = (s) => `background-image:url(data-wsi/box/${s.g ? 'gtex' : s.c}.webp?v=${V});background-position:${-(s.q % 8) * 150}px ${-Math.floor(s.q / 8) * 112}px`;
const meta = (s) => [s.em ? w('k_e') : s.st, s.sp === 'Human' ? w('human') : s.sp].filter(Boolean).join(' · ');
const el = (id, h) => { const v = document.createElement('section'); v.id = id; v.hidden = true; v.innerHTML = h; document.body.append(v); fill(v); return v; };

/* ---------------------------------------------------------------- the box */
function box() {
  if ($('#boxView')) return $('#boxView');
  const v = el('boxView', `<div class="vb"><b data-w="ws"></b><input id="bxQ" type="search"><select id="bxC"></select><span class="vg" id="bxF">${Object.keys(F).map(k => `<button data-f="${k}" aria-pressed="${k === 'all'}" data-w="bx_${k}"></button>`).join('')}</span><span id="bxN" role="status"></span><button id="bxX" class="x" data-wt="close">×</button></div><div id="bxB"></div>`);
  $('#bxX').onclick = shut; $('#bxQ').oninput = (e) => { q = e.target.value; draw(); }; $('#bxC').onchange = (e) => { chap = e.target.value; draw(); put(chap ? `#slides=${chap}` : '#slides'); };
  $('#bxF').onclick = (e) => { const f = e.target.dataset.f; if (!f) return; flt = f; for (const b of $('#bxF').children) b.setAttribute('aria-pressed', b === e.target); draw(); };
  $('#bxB').onclick = (e) => { const b = e.target.closest('[data-id]'); if (b) go(b.dataset.id); };
  document.addEventListener('keydown', (e) => { if (e.key !== 'Escape' || v.hidden || ($('#umView') && !$('#umView').hidden) || ($('#wsView') && !$('#wsView').hidden)) return; e.stopImmediatePropagation(); shut(); }, true);
  addEventListener('atlaslang', () => { if (!v.hidden) { head(); draw(); } if (cur && !$('#umView').hidden) info(); }); return v;
}
function head() { const l = w('bx_find'); $('#bxQ').placeholder = l; $('#bxQ').setAttribute('aria-label', l); $('#bxC').setAttribute('aria-label', w('bx_ch')); $('#bxC').innerHTML = `<option value="">${w('bx_ch')}</option>` + ORD.filter(c => ALL.some(s => s.c === c)).map(c => `<option value="${c}" ${c === chap ? 'selected' : ''}>${esc(cname(c))} (${ALL.filter(s => s.c === c).length})</option>`).join(''); }
function draw() {
  const W = q.trim().toLowerCase().split(/\s+/).filter(Boolean), L = ALL.filter(s => F[flt](s) && (!chap || s.c === chap) && W.every(x => `${s.n} ${s.a} ${s.s || ''} ${s.st || ''} ${s.sp || ''}`.toLowerCase().includes(x)));
  let h = '', c = ''; for (const s of L) { if (s.c !== c) { h += `${c ? '</div>' : ''}<h3>${esc(cname(s.c))}</h3><div class="bxG">`; c = s.c; } h += `<button data-id="${s.id}"><i style="${thumb(s)}"></i><span><b>${esc(A() ? s.a : s.n)}</b>${A() ? `<em class="en" dir="ltr">${esc(s.n)}</em>` : ''}<small>${esc(meta(s))}</small></span></button>`; }
  $('#bxN').textContent = w('bx_n', L.length);
  $('#bxB').innerHTML = `${h}${c ? '</div>' : ''}<h3>${w('bx_out')}</h3><p class="hint">${w('bx_out_t')}</p><ul class="bxL">${LINKS.map(([n, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(n)} ↗</a></li>`).join('')}</ul><small class="bxCr">${w('bx_cr')} <a href="https://histology.medicine.umich.edu/" target="_blank" rel="noopener">University of Michigan Histology</a>, <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a> · <a href="https://doi.org/10.5281/zenodo.11099099" target="_blank" rel="noopener">GTEx Project, NCI Imaging Data Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a></small>`;
}
export async function slidebox(c = chap) { await load(); chap = c || ''; const v = box(); v.hidden = false; document.body.classList.add('lesson'); head(); draw(); put(chap ? `#slides=${chap}` : '#slides'); }
const free = () => { if (!document.querySelector('#lesView:not([hidden]),#cmpView:not([hidden]),#wsView:not([hidden]),#boxView:not([hidden]),#umView:not([hidden])')) document.body.classList.remove('lesson'); };
function shut() { $('#boxView').hidden = true; free(); put(''); $('#goWs')?.focus(); }

/* ---------------------------------------------------------------- one slide */
export async function go(id) {
  await load(); const s = ALL.find(x => x.id === id); if (!s) return slidebox(); if (s.g) { leave(); return own.open(id); }
  const v = $('#umView') || el('umView', `<div class="vb"><button id="umAll" data-w="bx_back"></button><b id="umT"></b><button id="umP" data-wt="bx_prev">‹</button><button id="umN" data-wt="bx_next">›</button><button id="umL" aria-pressed="false"></button><button id="umI" data-w="bx_info" aria-pressed="false"></button><button id="umF" data-w="full"></button><button id="umX" class="x" data-wt="close">×</button></div><div id="umMain"><p id="umW" role="status"></p><iframe id="umO" allow="fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe><div id="umFast" hidden></div><div id="umS" role="status" hidden><span data-w="um_slow"></span> <a target="_blank" rel="noopener" data-w="bx_tab"></a></div></div><aside id="umCard"></aside>`);
  if (!v.dataset.on) {
    v.dataset.on = 1; $('#umX').onclick = () => { leave(); if ($('#boxView') && !$('#boxView').hidden) put(chap ? `#slides=${chap}` : '#slides'); else put(''); }; $('#umAll').onclick = () => { leave(); slidebox(); };
    const step = (d) => { const L = ALL.filter(x => !x.g), k = L.indexOf(cur); go(L[(k + d + L.length) % L.length].id); }; $('#umP').onclick = () => step(-1); $('#umN').onclick = () => step(1);
    $('#umI').onclick = () => { const c = $('#umCard'); c.hidden = !c.hidden; $('#umI').setAttribute('aria-pressed', !c.hidden); }; $('#umCard').hidden = innerWidth <= 760; $('#umI').setAttribute('aria-pressed', innerWidth > 760);
    $('#umL').onclick = () => { if ($('#umFast').hidden) quick(); else live(); }; $('#umO').onload = () => { if ($('#umO').src !== 'about:blank') { clearTimeout(late); $('#umS').hidden = true; } };
    $('#umF').onclick = () => { if (document.fullscreenElement) document.exitFullscreen(); else v.requestFullscreen?.().catch(() => {}); };
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !v.hidden && !document.fullscreenElement) { e.stopImmediatePropagation(); $('#umX').click(); } }, true);
  }
  if ($('#wsView') && !$('#wsView').hidden) own.close(); cur = s; v.hidden = false; document.body.classList.add('lesson'); $('#umW').textContent = w('bx_wait'); $('#umO').title = s.n; $('#umO').src = 'about:blank'; $('#umS').hidden = true; clearTimeout(late); if (fast(s)) quick(); else live(); info(); put(`#slide=${s.id}`); dispatchEvent(new CustomEvent('atlasseen', { detail: ['slide', s.id] }));
}
/* the reduced copy first; the live viewer only on request, or when there is no copy */
let vw = null, late = 0; const link = (s) => base + s.u.split('/').map(encodeURIComponent).join('/');
const key = () => { const b = $('#umL'), on = $('#umFast').hidden; b.hidden = !fast(cur); b.textContent = w(on ? 'um_fast' : 'um_live'); b.setAttribute('aria-pressed', on); };
async function quick() {
  const s = cur; clearTimeout(late); $('#umS').hidden = true; $('#umFast').hidden = false; key(); const O = await own.lib().catch(() => null); if (cur !== s || $('#umView').hidden) return; if (!O) return live();
  if (!vw) { vw = O({ element: $('#umFast'), drawer: 'canvas', showNavigationControl: false, visibilityRatio: 0.5, maxZoomPixelRatio: 3, animationTime: 0.6, gestureSettingsMouse: { clickToZoom: false, dblClickToZoom: true }, crossOriginPolicy: false }); vw.addHandler('open-failed', () => { if (!$('#umView').hidden) live(); }); }
  vw.canvas.setAttribute('role', 'img'); vw.canvas.setAttribute('aria-label', s.n); vw.close(); vw.open({ tileSource: { type: 'image', url: `${fast(s)}?v=1` } });
}
function live() {
  const s = cur, f = $('#umO'), u = link(s); $('#umFast').hidden = true; key(); if (f.src === new URL(u, location.href).href) return;
  $('#umS a').href = u; clearTimeout(late); late = setTimeout(() => { if (cur === s && $('#umFast').hidden) $('#umS').hidden = false; }, 10000); f.src = u;
}
function leave() { clearTimeout(late); const v = $('#umView'); if (!v || v.hidden) return; v.hidden = true; $('#umO').src = 'about:blank'; if (document.fullscreenElement) document.exitFullscreen(); free(); }
function info() {
  const s = cur; key(); $('#umT').textContent = A() ? s.a : s.n;
  $('#umCard').innerHTML = `<h2>${A() ? `${esc(s.a)} <small dir="ltr">${esc(s.n)}</small>` : esc(s.n)}</h2><dl class="mt"><dt>${w('x_organ')}</dt><dd>${esc(cname(s.c))}</dd><dt>${w('x_kind')}</dt><dd>${w(s.em ? 'k_e' : 'k_l')}</dd>${s.em ? '' : `<dt>${w('x_stain')}</dt><dd>${esc(s.st || w('x_no'))}</dd>`}<dt>${w('x_species')}</dt><dd>${esc(s.sp === 'Human' ? w('human') : s.sp || w('x_no'))}</dd>${s.x ? `<dt>${w('x_mag')}</dt><dd dir="ltr">${s.x}×</dd>` : ''}</dl>${s.s ? `<h3>${w('bx_look')}</h3><ul dir="ltr">${s.s.split(/,\s*/).map(x => `<li>${esc(x)}${ar(x, ' <em>', '</em>')}</li>`).join('')}</ul>` : ''}<p class="hint">${w(fast(s) ? 'um_two' : 'bx_um')}</p><a class="lk" href="${esc(base + s.u.split('/').map(encodeURIComponent).join('/'))}" target="_blank" rel="noopener">${w('bx_tab')} ↗</a> <button class="lk" data-ch="${s.c}">${w('pics')}</button><small>© Regents of the University of Michigan; <a href="https://histology.medicine.umich.edu/" target="_blank" rel="noopener">Michigan Histology</a> (M. Hortsch), <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a></small>`;
  $('#umCard').onclick = (e) => { const c = e.target.dataset.ch; if (c) { leave(); if ($('#boxView')) $('#boxView').hidden = true; free(); location.hash = `#chapter=${c}`; } };
}
const hash = () => { let m = /^#slides(?:=([a-z_]+))?$/.exec(location.hash); if (m) return slidebox(m[1] || '').catch(console.error); m = /^#slide=(m\d+)$/.exec(location.hash); if (m) go(m[1]).catch(console.error); };
addEventListener('hashchange', hash); hash(); $('#goWs').onclick = () => slidebox('').catch(console.error);
