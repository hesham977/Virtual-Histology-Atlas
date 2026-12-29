/* Around the pictures: facts of each picture (organ, stain, technique, magnification, species, scale), side-by-side comparison, learning path with objectives,
   progress kept in this browser, student and teaching mode, and the way to the other atlases. Data: data-learn/. Addresses: #path, #compare, #compare=5 */
import { t, lang } from './i18n.js?v=ui58';
import { w, fill } from './words2.js?v=ui58';
import { ar } from './terms.js?v=ui58';
import { api } from './histo.js?v=ui58';
import { store } from './store.js?v=ui58';

const $ = (s) => document.querySelector(s), V = 'ui58', KEY = 'histo.progress', JS = {};
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const json = (u) => JS[u] ||= fetch(`${u}?v=${V}`).then(r => { if (!r.ok) throw new Error(u); return r.json(); }).catch(e => { delete JS[u]; throw e; });
const el = (h) => { const d = document.createElement('div'); d.innerHTML = h; return d.firstElementChild; };

/* ---------------------------------------------------------------- progress: only in this browser */
let P = { s: {}, q: {}, o: null, last: null, w: [] };
try { P = { ...P, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch { /* storage blocked: the page works without it */ }
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(P)); } catch { /* storage blocked */ } };
export const progress = {
  answer(set, ok) { const a = P.q[set] ||= [0, 0]; a[1]++; if (ok) a[0]++; save(); },
  ospe(a, b) { if (!P.o || a / b > P.o[0] / P.o[1]) P.o = [a, b]; save(); }, get: () => P
};
addEventListener('atlasanswer', (e) => progress.answer(...e.detail)); addEventListener('atlasseen', (e) => { if (e.detail[0] === 'slide' && !P.w.includes(e.detail[1])) { P.w.push(e.detail[1]); save(); } });

/* ---------------------------------------------------------------- facts of a picture, read from its own text; what the source does not say is not guessed */
const STAINS = [[/immunofluor|fluorescen/i, 'Immunofluorescence'], [/immunohistochem|\bDAB\b|antibody/i, 'Immunohistochemistry'], [/aldehyde[- ]fuchsin/i, 'Aldehyde fuchsin'], [/masson/i, 'Masson trichrome'], [/mallory/i, 'Mallory'], [/trichrome/i, 'Trichrome'], [/verhoeff/i, 'Verhoeff'], [/elastic van gieson|EVG/i, 'Elastic Van Gieson'], [/van gieson/i, 'Van Gieson'], [/orcein/i, 'Orcein'], [/resorcin/i, 'Resorcin–fuchsin'], [/alcian/i, 'Alcian blue'], [/mucicarmine/i, 'Mucicarmine'], [/\bPAS\b|periodic acid/i, 'PAS'], [/luxol/i, 'Luxol fast blue'], [/osmi(um|c)/i, 'Osmium'], [/golgi (stain|method|silver)/i, 'Golgi silver'], [/silver|reticulin/i, 'Silver'], [/cresyl|nissl stain/i, 'Cresyl violet'], [/toluidine/i, 'Toluidine blue'], [/methylene blue/i, 'Methylene blue'], [/wright|giemsa|leishman|romanowsky|blood smear|blood film/i, 'Romanowsky type'], [/iron[- ]h(a)?ematoxylin/i, 'Iron hematoxylin'], [/H\s?&\s?E|h(a)?ematoxylin (and|&) eosin/i, 'H&E'], [/unstained|ground (bone|section)/i, 'Unstained'], [/oil red|sudan/i, 'Fat stain']];
const SPECIES = [[/\bhuman\b|homo sapiens/i, 'human'], [/\bmouse|\bmurine/i, 'Mouse'], [/\brats?\b/i, 'Rat'], [/\brabbit/i, 'Rabbit'], [/\bmonkey|macaque/i, 'Monkey'], [/\bcats?\b|feline|kitten/i, 'Cat'], [/\bdogs?\b|canine (?!tooth)/i, 'Dog'], [/guinea pig/i, 'Guinea pig'], [/\bpig\b|porcine/i, 'Pig'], [/bovine|\bcow\b|calf\b/i, 'Bovine'], [/\bsheep|ovine/i, 'Sheep'], [/\bfrog/i, 'Frog'], [/\bhamster/i, 'Hamster'], [/\bchick/i, 'Chick'], [/\bhorse|equine/i, 'Horse'], [/whitefish/i, 'Whitefish']];
export function facts(it, k, chapter) {
  const s = `${it.t} ${it.desc}`, x = {}, first = (L) => (L.find(([r]) => r.test(s)) || [])[1];
  x.kind = w(`k_${k in { l: 1, e: 1, b: 1, d: 1 } ? k : 'l'}`);
  if (k !== 'e' && k !== 'd') x.stain = it.src === 'hpa' && !first(STAINS) ? 'Immunohistochemistry' : first(STAINS);
  const m = [...new Set([...s.matchAll(/(?:^|[^\w.])(\d{1,3}(?:,\d{3})+|\d{1,6})\s?[x×](?![\w])/gi)].map(y => y[1]))].slice(0, 4), m1 = /[x×]\s?(\d{2,6})\b/i.exec(s); if (!m.length && m1) m.push(m1[1]); if (m.length) x.mag = m.map(y => `${y}×`).join(', '); else if (it.mpp) x.mag = '20× (scan)';
  const sp = first(SPECIES); if (it.src === 'hpa') x.species = w('human'); else if (sp) x.species = sp === 'human' ? w('human') : sp;
  if (it.mpp) x.scale = `${it.mpp.toFixed(2)} µm/px`;
  x.organ = `${chapter}${it.sub ? ` › ${it.sub.split(' › ')[0]}` : it.topic && !/^(Michigan|SecondLook|More micro|Human slides)/.test(it.topic) && it.topic !== chapter ? ` › ${it.topic}` : ''}`;
  return x;
}
const factRow = (x) => [['x_organ', x.organ], ['x_kind', x.kind], ['x_stain', x.stain, x.kind !== w('k_e') && x.kind !== w('k_d')], ['x_mag', x.mag, 1], ['x_species', x.species, 1], ['x_scale', x.scale]].filter(([, v, must]) => v || must).map(([k, v]) => `<span class="${v ? '' : 'no'}"><i>${w(k)}</i><bdi>${esc(v || w('x_no'))}</bdi></span>`).join('');
let now = null;
addEventListener('atlas:image', ({ detail: d }) => {
  now = d; const c = api.index().chapters.find(x => x.id === d.id), box = $('#hDesc'); if (!d.quiz) { (P.s[d.id] ||= []).includes(d.n) || P.s[d.id].push(d.n); P.last = [d.id, d.n]; save(); }
  try { history.replaceState(null, '', `#image=${d.id}.${d.n + 1}`); } catch { /* framed page */ }
  box.insertAdjacentHTML('afterbegin', `<div class="facts">${factRow(facts(d.it, d.k, c.name))}</div>`);
  const r = el(`<div class="acts">${d.it.ws ? `<button data-a="ws">${w('ws_open')}</button>` : ''}<button data-a="cmp">${w('cmp')}</button></div>`); box.firstElementChild.after(r);
  r.onclick = async (e) => { const a = e.target.dataset.a; if (a === 'ws') { const m = await import('./slides.js?v=ui58'), s = (await m.slides()).find(x => x.id === d.it.ws[0]); m.open(s.id, s.pi.indexOf(d.it.ws[1]), { a: 5, b: 10, c: 20 }[d.it.id.slice(-1)]); } else if (a === 'cmp') pair([d.id, d.n]); };
});

/* ---------------------------------------------------------------- learning path */
const bar = (a, b) => `<span class="pbar"><i style="width:${b ? Math.min(100, Math.round(a / b * 100)) : 0}%"></i></span>`;
addEventListener('atlas:gallery', async ({ detail: { id, c, box } }) => {
  if (!/^#image|^#chapter=/.test(location.hash) || !location.hash.includes(id)) try { history.replaceState(null, '', `#chapter=${id}`); } catch { /* framed page */ }
  box.style.visibility = 'hidden'; const show = () => { box.style.visibility = ''; }, late = setTimeout(show, 1500); try { await goals(id, c, box); } finally { clearTimeout(late); show(); }
});
const BX = new Set(['cells_structures', 'tissues_epithelium', 'tissues_connective', 'tissues_muscle', 'tissues_nervous', 'organs_cardiovascular', 'organs_lymphoid', 'organs_skin', 'organs_respiratory', 'organs_digestive', 'organs_urinary', 'organs_endocrine', 'organs_reproductive', 'organs_eye', 'organs_ear']);
async function goals(id, c, box) {
  const D = (await json('data-learn/paths.json').catch(() => ({})))[id]; if (!D || !box.querySelector('header') || api.here()[0] !== id || $('#hGal').hidden) return;
  const LX = await json('data-les/index.json').catch(() => []), seen = (P.s[id] || []).length, q = P.q[D.q] || [0, 0], A = lang() === 'ar';
  const les = D.l.map(x => { const [k, i] = x.split('.'), l = LX.find(y => y.k === k); return l ? `<a href="#lecture=${x}">${esc(l.q[i - 1])}</a>` : ''; }).join('');
  const { slides } = D.s.length ? await json('data-wsi/index.json').catch(() => ({ slides: [] })) : { slides: [] };
  const sl = D.s.map(s => { const y = slides.find(z => z.id === s); return y ? `<a href="#slide=${s}">${esc(A ? y.na : y.name)}</a>` : ''; }).join(''), md = D.m.map(m => `<a href="#model=${m}" data-md="${m}">${m}</a>`).join(''), ot = D.x.map(([k, n, u]) => `<a href="${u}" target="_blank" rel="noopener">${esc(t(k))}: ${esc(n)} ↗</a>`).join('');
  box.querySelector('.lp')?.remove();
  const n = el(`<details class="lp" ${innerWidth > 760 && !teaching() ? 'open' : ''}><summary>${w('goals')}<span class="pr">${w('seen', seen, c.n)}${bar(seen, c.n)}</span>${q[1] ? `<span class="pr">${w('right', q[0], q[1])}${bar(q[0], q[1])}</span>` : ''}</summary>
    <div class="lpB"><ol>${D.o.map((o, k) => `<li>${esc(A ? D.a[k] : o)}</li>`).join('')}</ol><dl>${les ? `<dt>${t('lectures')}</dt><dd>${les}</dd>` : ''}${sl || BX.has(id) ? `<dt>${w('ws')}</dt><dd>${sl}${BX.has(id) ? `<a href="#slides=${id}">${w('bx_back')}: ${esc(c.name)}</a>` : ''}</dd>` : ''}${md ? `<dt>${t('m3_btn')}</dt><dd>${md}</dd>` : ''}<dt>${t('h_test')}</dt><dd><button data-q="${D.q}">${t('mode_mcq')}</button><button data-o="${D.q}">${w('os')}</button></dd>${ot ? `<dt>${w('others')}</dt><dd>${ot}</dd>` : ''}</dl></div></details>`);
  box.querySelector('header').after(n);
  import('./m3d/words-of.js?v=ui58').then(async m => { await m.load(); for (const a of n.querySelectorAll('[data-md]')) a.textContent = m.t(`m_${a.dataset.md}`); }).catch(() => {});
  n.onclick = (e) => { const b = e.target.closest('button'); if (b?.dataset.q) dispatchEvent(new CustomEvent('atlasquiz', { detail: b.dataset.q })); else if (b?.dataset.o) import('./ospe.js?v=ui58').then(m => m.open(b.dataset.o)); };
}
addEventListener('atlas:home', ({ detail: { box } }) => {
  try { if (/^#(image|chapter)=/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); } catch { /* framed page */ }
  const IX = api.index(), last = P.last && IX.chapters.find(c => c.id === P.last[0]), n = el(`<div class="keys4"></div>`);
  const key = (id, ic, a, b, fn) => { const x = el(`<button class="k4"><svg viewBox="0 0 24 24">${ic}</svg><span><b>${a}</b><small>${b}</small></span></button>`); x.onclick = fn; n.append(x); };
  key('path', '<path d="M5 20c0-5 14-3 14-8S7 9 7 4M4 20h2M18 12h2M6 4h2"/>', w('path'), w('seen', Object.values(P.s).reduce((a, x) => a + x.length, 0), IX.chapters.reduce((a, c) => a + c.n, 0)), path);
  key('cmp', '<path d="M4 5h7v14H4zM13 5h7v14h-7z"/>', w('cmp'), w('cmp_t'), () => compare());
  if (last) key('last', '<path d="M12 7v5l3 2M4 12a8 8 0 1 0 2.500-5.800M4 4v4h4"/>', w('cont'), esc(last.titles[P.last[1]] || last.name), () => api.image(...P.last));
  box.querySelector('header')?.after(n);
});
export async function path() {
  const D = await json('data-learn/paths.json'), IX = api.index(), A = lang() === 'ar', v = view('path', w('path'));
  v.innerHTML = `<p class="hint">${w('local')} <button class="lk" id="lpClr">${w('reset')}</button></p><div class="lpG">${IX.chapters.map(c => { const d = D[c.id], s = (P.s[c.id] || []).length, q = P.q[d.q] || [0, 0]; return `<section><h3><button data-c="${c.id}">${esc(c.name)}${ar(c.name, ' <em>', '</em>')}</button></h3><small>${w('seen', s, c.n)}${bar(s, c.n)}</small>${q[1] ? `<small>${w('right', q[0], q[1])}${bar(q[0], q[1])}</small>` : ''}<ul>${d.o.map((o, k) => `<li>${esc(A ? d.a[k] : o)}</li>`).join('')}</ul></section>`; }).join('')}</div>`;
  v.onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.c) { shut(); api.gallery(b.dataset.c); } else if (b.id === 'lpClr') { if (b.dataset.y) { P = { s: {}, q: {}, o: null, last: null, w: [] }; save(); path(); } else { b.dataset.y = 1; b.textContent = w('sure'); } } };
}

/* one sheet for the learning path and the comparison */
let mode = '';
function view(m, title) {
  mode = m; let v = $('#cmpView');
  if (!v) { v = el('<section id="cmpView"><div class="vb" id="cmpBar"><b id="cmpT"></b><span id="cmpK"></span><button id="cmpX" class="x">×</button></div><div id="cmpB"></div></section>'); document.body.append(v); $('#cmpX').onclick = shut;
    document.addEventListener('keydown', (e) => { if (v.hidden || e.target.matches('input,select')) return; if (e.key === 'Escape') { e.stopImmediatePropagation(); shut(); } else if (mode === 'pair' && at >= 0 && /^Arrow(Left|Right)$/.test(e.key)) { e.stopImmediatePropagation(); step(e.key === 'ArrowRight' ? 1 : -1); } }, true); }
  $('#cmpX').setAttribute('aria-label', w('close')); $('#cmpT').textContent = title; $('#cmpK').innerHTML = ''; v.className = m; v.hidden = false; document.body.classList.add('lesson'); $('#cmpB').onclick = null; $('#cmpB').scrollTop = 0;
  try { history.replaceState(null, '', `#${m === 'path' ? 'path' : 'compare'}`); } catch { /* framed page */ } return $('#cmpB');
}
function shut() { $('#cmpView').hidden = true; document.body.classList.remove('lesson'); try { history.replaceState(null, '', location.pathname + location.search); } catch { /* framed page */ } }

/* ---------------------------------------------------------------- comparison */
let at = -1, keep = null;
export async function compare() {
  const L = await json('data-learn/compare.json'), v = view('list', `${w('cmp')} · ${w('cmp_t')}`); let g = '', h = '';
  const A = lang() === 'ar'; const O = [...new Set(L.map(x => x.g))]; L.map((x, k) => [x, k]).sort((p, q) => O.indexOf(p[0].g) - O.indexOf(q[0].g) || p[1] - q[1]).forEach(([x, k]) => { if (x.g !== g) { h += `${g ? '</div>' : ''}<h3>${esc(A ? x.ga : x.g)}</h3><div class="cg">`; g = x.g; } h += `<button data-k="${k}"><i style="${api.thumb(...x.a)}"></i><i style="${api.thumb(...x.b)}"></i><span>${esc(A ? x.ta : x.t)}</span></button>`; });
  v.innerHTML = h + '</div>'; v.onclick = (e) => { const b = e.target.closest('[data-k]'); if (b) show(+b.dataset.k); };
}
async function step(d) { const L = await json('data-learn/compare.json'); show((at + d + L.length) % L.length); }
async function show(k) {
  const x = (await json('data-learn/compare.json'))[k]; if (!x) return compare(); at = k; const A = lang() === 'ar'; await two(x.a, x.b, A ? x.ta : x.t, A ? x.da : x.d); try { history.replaceState(null, '', `#compare=${k + 1}`); } catch { /* framed page */ }
  $('#cmpK').innerHTML = `<button data-s="-1" aria-label="${t('h_prev')}">‹</button><button data-s="0">${w('cmp_t')}</button><button data-s="1" aria-label="${t('h_next')}">›</button>`;
  $('#cmpK').onclick = (e) => { const s = e.target.dataset.s; if (s === '0') compare(); else if (s) step(+s); };
}
/* any two pictures: the open one and a second one chosen from the same or another chapter */
function pair(a) {
  keep = a; const IX = api.index(), v = view('pick', w('cmp_pick')); v.innerHTML = `<div class="pk1"><select>${IX.chapters.map(c => `<option value="${c.id}" ${c.id === a[0] ? 'selected' : ''}>${esc(c.name)}</option>`).join('')}</select><input type="search" placeholder="${esc(t('h_search_ph'))}" aria-label="${esc(t('h_search_ph'))}"></div><div class="cg one"></div>`;
  const s = v.querySelector('select'), i = v.querySelector('input'), go = () => { const c = IX.chapters.find(x => x.id === s.value), W = i.value.trim().toLowerCase().split(/\s+/).filter(Boolean); v.querySelector('.cg').innerHTML = c.titles.map((q, n) => [q, n]).filter(([, n]) => W.every(y => c.words[n].includes(y))).slice(0, 160).map(([q, n]) => `<button data-n="${n}"><i style="${api.thumb(c.id, n)}"></i><span>${esc(q)}</span></button>`).join(''); };
  s.onchange = i.oninput = go; go(); v.onclick = (e) => { const b = e.target.closest('[data-n]'); if (b) { at = -1; two(keep, [s.value, +b.dataset.n], w('cmp'), ''); } };
}
async function two(a, b, title, text) {
  const v = view('pair', title), I = await Promise.all([a, b].map(async ([c, n]) => { const x = api.index().chapters.find(y => y.id === c); return [(await api.chapter(c)).items[n], x.k[n], x.name, c, n]; }));
  v.innerHTML = `${text ? `<p class="ct" dir="auto">${esc(text)}</p>` : ''}<div class="tw">${I.map(([it, k, nm, c]) => `<figure><div class="pz"><img src="${store(c)}img/${it.id}.webp?v=h24" alt="${esc(it.t)}" draggable="false">${it.mpp ? '<span class="sb"><i></i><b></b></span>' : ''}</div><figcaption><b>${esc(it.t)}</b><div class="facts">${factRow(facts(it, k, nm))}</div><small>${esc(it.by || '')} ${it.lu ? `<a href="${esc(it.lu)}" target="_blank" rel="noopener">${esc(it.lic)}</a>` : esc(it.lic || 'CC BY-NC-SA 4.0')} · <a href="${esc(it.link)}" target="_blank" rel="noopener">${t('h_source')}</a></small></figcaption></figure>`).join('')}</div>`;
  v.querySelectorAll('.pz').forEach((p, k) => zoomer(p, I[k][0]));
}
const nice = (u) => { const p = 10 ** Math.floor(Math.log10(u)); return [5, 2, 1].map(k => k * p).find(k => k <= u); };
function zoomer(p, it) {
  const im = p.firstChild, S = { z: 1, x: 0, y: 0 }, Q = new Map(); let pd = 0;
  const put = () => { const lx = im.clientWidth * (S.z - 1) / 2 + 40, ly = im.clientHeight * (S.z - 1) / 2 + 40; S.x = Math.max(-lx, Math.min(lx, S.x)); S.y = Math.max(-ly, Math.min(ly, S.y)); if (S.z === 1) S.x = S.y = 0; im.style.transform = `translate(${S.x}px,${S.y}px) scale(${S.z})`;
    if (it.mpp && im.clientWidth) { const u = it.mpp * it.w / (im.clientWidth * S.z), n = nice(u * 110), s = p.querySelector('.sb'); s.firstChild.style.width = `${n / u}px`; s.lastChild.textContent = n >= 1000 ? `${n / 1000} mm` : `${n} µm`; } };
  const zoom = (f, cx, cy) => { const r = p.getBoundingClientRect(), z = Math.max(1, Math.min(10, S.z * f)), k = z / S.z, x = (cx ?? r.left + r.width / 2) - r.left - r.width / 2, y = (cy ?? r.top + r.height / 2) - r.top - r.height / 2; S.x = x - (x - S.x) * k; S.y = y - (y - S.y) * k; S.z = z; put(); };
  p.addEventListener('wheel', (e) => { e.preventDefault(); zoom(Math.exp(-e.deltaY * 0.0015), e.clientX, e.clientY); }, { passive: false }); p.addEventListener('dblclick', () => { S.z = 1; put(); });
  p.addEventListener('pointerdown', (e) => { p.setPointerCapture(e.pointerId); Q.set(e.pointerId, [e.clientX, e.clientY]); pd = 0; });
  p.addEventListener('pointermove', (e) => { const a = Q.get(e.pointerId); if (!a) return; if (Q.size === 1) { S.x += e.clientX - a[0]; S.y += e.clientY - a[1]; put(); } Q.set(e.pointerId, [e.clientX, e.clientY]); if (Q.size === 2) { const [m, n] = [...Q.values()], d = Math.hypot(m[0] - n[0], m[1] - n[1]); if (pd) zoom(d / pd, (m[0] + n[0]) / 2, (m[1] + n[1]) / 2); pd = d; } });
  const up = (e) => { Q.delete(e.pointerId); pd = 0; }; p.addEventListener('pointerup', up); p.addEventListener('pointercancel', up);
  p.tabIndex = 0; p.setAttribute('role', 'group'); p.setAttribute('aria-label', it.t); p.addEventListener('keydown', (e) => { if (e.key === '+' || e.key === '=') zoom(1.3); else if (e.key === '-') zoom(1 / 1.3); });
  im.onload = put; new ResizeObserver(put).observe(p);
}

/* ---------------------------------------------------------------- student or teaching mode. Teaching: the picture fills the screen, names are large, the panel is away */
const teaching = () => document.body.classList.contains('teach');
const tb = $('#modeBtn');
function setMode(on) { document.body.classList.toggle('teach', on); tb.setAttribute('aria-pressed', on); tb.title = w(on ? 'student' : 'teach'); tb.setAttribute('aria-label', tb.title); if (on) $('#side').classList.add('closed'); else if (innerWidth > 760) $('#side').classList.remove('closed'); try { localStorage.setItem('histo.mode', on ? 'teach' : 'student'); } catch { /* storage blocked */ } setTimeout(api.refresh, 320); }
tb.onclick = () => setMode(!teaching()); let m0 = ''; try { m0 = localStorage.getItem('histo.mode'); } catch { /* storage blocked */ } setMode(m0 === 'teach');
/* a wide picture area on computers too: one key hides everything but the picture */
const fb = el(`<button id="hFull" class="icon" data-wt="full"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>`); $('#hZoom').append(fb); fill($('#hZoom'));
fb.onclick = () => { if (document.fullscreenElement) document.exitFullscreen(); else $('#hViewer').requestFullscreen?.().then(() => setTimeout(api.refresh, 200)).catch(() => {}); };
addEventListener('atlaslang', () => { setMode(teaching()); if ($('#cmpView') && !$('#cmpView').hidden) { if (mode === 'path') path(); else if (mode === 'list') compare(); } });
const hash = async () => { if (!api.index()) { for (let k = 0; k < 100 && !api.index(); k++) await new Promise(r => setTimeout(r, 100)); } const h = location.hash; if (h === '#path') path(); else if (h === '#compare') compare(); else { const m = /^#compare=(\d+)$/.exec(h); if (m) show(m[1] - 1); } };
addEventListener('hashchange', hash); if (/^#(path|compare)/.test(location.hash)) hash().catch(console.error);
