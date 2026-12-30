/* OSPE stations: a marked structure to name and a question about it, with a clock. The questions are the picture questions of the question bank (data-qbank/). Address: #ospe */
import { t } from './i18n.js?v=ui58';
import { w } from './words2.js?v=ui58';
import { ar } from './terms.js?v=ui58';
import { store } from './store.js?v=ui58';

const $ = (s) => document.querySelector(s), HD = 'data-histo/', QV = 'q6', JS = {};
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const json = (u) => JS[u] ||= fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); }).catch(e => { delete JS[u]; throw e; });
const pic = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error(src)); i.src = src; });
const mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

/* a picture with one structure marked and no name on it: im = { c: chapter, id: picture, l: number of the label } */
export async function marked(cv, im) {
  const it = (await json(`${HD}${im.c}.json?v=ui58`)).items.find(x => x.id === im.id), L = it.labels[im.l], [a, s] = await Promise.all([pic(`${store(im.c)}img/${it.id}.webp?v=h24`), pic(`${store(im.c)}lab/${it.id}.webp?v=h24`)]);
  cv.width = a.width; cv.height = a.height; const g = cv.getContext('2d'); g.drawImage(a, 0, 0); g.drawImage(s, L.sx, L.sy, L.sw, L.sh, L.x, L.y, L.w, L.h); cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', t('h_which')); return it;
}
export const credit = (it) => `${esc(it.by || t(it.src === 'michigan' || it.src === 'umsl' ? 'h_cred_um' : 'h_cred_vcu'))} · ${esc(it.lic || 'CC BY-NC-SA 4.0')}`;

let S = null, clock = 0, v = null;
function shell() {
  if (v) return; v = document.createElement('section'); v.id = 'osView'; v.hidden = true;
  v.innerHTML = '<div class="vb"><b id="osT"></b><span id="osP"></span><span id="osC" role="timer"></span><button id="osX" class="x">×</button></div><div id="osB"></div>'; document.body.append(v); $('#osX').onclick = close;
  document.addEventListener('keydown', (e) => { if (!v.hidden && e.key === 'Escape') { e.stopImmediatePropagation(); close(); } }, true); addEventListener('atlaslang', () => { if (!v.hidden) { $('#osT').textContent = w('os'); if (!S) start(); } });
}
export function close() { clearInterval(clock); S = null; v.hidden = true; document.body.classList.remove('lesson'); try { history.replaceState(null, '', location.pathname + location.search); } catch { /* framed page */ } }
export async function open(set) { shell(); S = null; clearInterval(clock); $('#osT').textContent = w('os'); $('#osX').setAttribute('aria-label', w('close')); v.hidden = false; document.body.classList.add('lesson'); try { history.replaceState(null, '', '#ospe'); } catch { /* framed page */ } await start(set); }
let sec = 90;
async function start(set = '') {
  const I = await json(`data-qbank/index.json?v=${QV}`); $('#osP').textContent = $('#osC').textContent = '';
  $('#osB').innerHTML = `<div class="os0"><p>${w('os_t')}</p><p class="hint">${w('en_only')}</p><h4>${t('qb_sets')}</h4><div class="chips" id="osS"><button data-s="" class="${set ? '' : 'on'}">${w('os_all')}</button>${I.sets.map(s => `<button data-s="${s.id}" class="${s.id === set ? 'on' : ''}">${esc(t('qs_' + s.id))}</button>`).join('')}</div><h4>${w('os_time')}</h4><div class="chips" id="osM">${[60, 90, 120, 0].map(s => `<button data-t="${s}" class="${s === sec ? 'on' : ''}">${s ? `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}` : w('os_none')}</button>`).join('')}</div><button class="gold big" id="osG">${w('os_go')}</button></div>`;
  for (const id of ['#osS', '#osM']) $(id).onclick = (e) => { const b = e.target.closest('button'); if (!b) return; for (const x of $(id).children) x.classList.toggle('on', x === b); };
  $('#osG').onclick = async () => {
    sec = +$('#osM .on').dataset.t; const ids = $('#osS .on').dataset.s ? [$('#osS .on').dataset.s] : I.sets.map(s => s.id), Q = (await Promise.all(ids.map(id => json(`data-qbank/${I.sets.find(s => s.id === id).file}?v=${QV}`)))).flatMap(x => x.questions).filter(q => q.im), by = {};
    for (const q of Q) (by[q.st] ||= []).push(q); S = { L: mix(Object.values(by)).slice(0, 10).map(q => ({ q, o: q.map(x => mix(x.options.map((_, k) => k))), a: [], used: 0 })), i: 0 }; station();
  };
}
function station() {
  const x = S.L[S.i]; clearInterval(clock); $('#osP').textContent = w('os_st', S.i + 1, S.L.length); let left = sec;
  const time = () => { $('#osC').textContent = sec ? `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}` : ''; $('#osC').classList.toggle('low', !!sec && left <= 10); }; time();
  if (sec) clock = setInterval(() => { left--; time(); if (left <= 0) next(); }, 1000);
  $('#osB').innerHTML = `<div class="os1"><div class="osI"><canvas></canvas><small></small></div><div class="osQ">${x.q.map((q, n) => `<fieldset><legend>${n + 1}. ${esc(q.stem)}</legend>${x.o[n].map(k => `<label><input type="radio" name="q${n}" value="${k}"><span>${esc(q.options[k])}</span></label>`).join('')}</fieldset>`).join('')}<button class="gold" id="osN">${S.i + 1 < S.L.length ? w('os_nx') : t('finish')}</button></div></div>`;
  $('#osB').scrollTop = 0; marked($('#osB canvas'), x.q[0].im).then(it => { const m = $('#osB .osI small'); if (m) m.innerHTML = credit(it); }).catch(console.error);
  $('#osB').onchange = (e) => { x.a[+e.target.name.slice(1)] = +e.target.value; }; $('#osN').onclick = next;
}
function next() { if (!S) return; clearInterval(clock); S.i++; if (S.i < S.L.length) station(); else end(); }
function end() {
  const all = S.L.flatMap(x => x.q.map((q, n) => [x, q, n])), ok = all.filter(([x, q, n]) => x.a[n] === q.answer).length; $('#osP').textContent = $('#osC').textContent = '';
  for (const [x, q, n] of all) dispatchEvent(new CustomEvent('atlasanswer', { detail: [q.set || q.st.split('-')[0], x.a[n] === q.answer] })); import('./learn.js?v=ui58').then(m => m.progress.ospe(ok, all.length));
  $('#osB').innerHTML = `<div class="osE"><h2>${w('os_end', ok, all.length)}</h2><button class="gold" id="osR">${w('again')}</button><h3>${w('os_rev')}</h3>${S.L.map((x, k) => `<article><canvas data-k="${k}"></canvas><div>${x.q.map((q, n) => `<p><b>${esc(q.stem)}</b></p><ul>${x.o[n].map(o => `<li class="${o === q.answer ? 'ok' : o === x.a[n] ? 'bad' : ''}">${esc(q.options[o])}<small>${esc(q.why[o])}</small></li>`).join('')}</ul>`).join('')}</div></article>`).join('')}</div>`;
  $('#osB').scrollTop = 0; $('#osB').onchange = null; const L = S.L; S = null; for (const c of $('#osB').querySelectorAll('canvas')) marked(c, L[c.dataset.k].q[0].im).catch(console.error); $('#osR').onclick = () => start();
}
const hash = () => { if (location.hash === '#ospe') open().catch(console.error); }; addEventListener('hashchange', hash); hash(); $('#goOs').onclick = () => open().catch(console.error);
