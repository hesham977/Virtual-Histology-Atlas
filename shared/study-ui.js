/* Help for the student, the same file in the four atlases: a first visit in three steps, the size of the lecture text, and remarks to the author.
   Nothing is sent by itself: a remark opens as a message in the mail program of the reader. (c) Prof. Hesham N. Mustafa */
const root = document.documentElement, AT = root.dataset.atlas, $ = (s) => document.querySelector(s), ar = () => root.lang === 'ar', L = (e, a) => (ar() ? a : e);
const get = (k) => { try { return localStorage.getItem(k); } catch { return null; } }, put = (k, v) => { try { localStorage.setItem(k, v); } catch { /* storage blocked */ } };
const MAIL = 'hesham9770@gmail.com', NAME = { site: ['3D Anatomy Atlas', 'أطلس التشريح'], histology: ['Virtual Histology Atlas', 'أطلس الهستولوجي'], embryology: ['Virtual Embryology Atlas', 'أطلس الأجنة'], radiology: ['Virtual Radiology Atlas', 'أطلس الأشعة'] }[AT];
const el = (tag, o = {}, ...kids) => { const e = Object.assign(document.createElement(tag), o); e.append(...kids); return e; };
const svg = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;

/* 1 size of the lecture text: 100, 115, 130, 150 % */
const SZ = [1, 1.15, 1.3, 1.5]; let z = Math.max(0, SZ.indexOf(+get('atlas.text')));
const size = () => { root.style.setProperty('--tz', SZ[z]); root.classList.toggle('tz', z > 0); };
size();
function sizeKey() {
  const bar = $('#lesBar') || $('#learn .lnh'); if (!bar || $('#txtKey')) return;
  const b = el('button', { id: 'txtKey', type: 'button' }), say = () => { b.innerHTML = '<span>A</span><b>A</b>'; b.title = L(`Text size: ${SZ[z] * 100 | 0}%`, `حجم النص: ${SZ[z] * 100 | 0}%`); b.setAttribute('aria-label', b.title); b.classList.toggle('on', z > 0); };
  b.onclick = (e) => { e.stopPropagation(); z = (z + 1) % SZ.length; put('atlas.text', SZ[z]); size(); say(); };
  say(); bar.append(b); new MutationObserver(say).observe(root, { attributes: true, attributeFilter: ['lang'] });
}

/* 2 remarks about the atlas */
function remark() {
  const d = el('dialog', { id: 'fbBox', dir: L('ltr', 'rtl') }), kinds = [L('Error in the content', 'خطأ علمي'), L('Technical problem', 'مشكلة تقنية'), L('Suggestion', 'اقتراح')]; let kind = 0;
  const ks = el('div', { className: 'fk' }, ...kinds.map((k, i) => el('button', { type: 'button', textContent: k, className: i ? '' : 'on', onclick: (e) => { kind = i; for (const b of ks.children) b.classList.toggle('on', b === e.target); } })));
  const tx = el('textarea', { rows: 5, maxLength: 1500, placeholder: L('Write your remark here', 'اكتب ملاحظتك هنا') }); tx.setAttribute('aria-label', tx.placeholder);
  const at = location.origin + location.pathname + location.hash, out = el('p', { className: 'fo' }); out.setAttribute('role', 'status');
  const text = () => `${tx.value.trim()}\n\n---\n${kinds[kind]}\n${NAME[0]}\n${at}\n${innerWidth} x ${innerHeight}, ${root.lang}`;
  const need = () => { if (tx.value.trim()) return false; out.textContent = L('Write the remark first.', 'اكتب الملاحظة أولًا.'); tx.focus(); return true; };
  const shut = () => { d.close(); d.remove(); };
  d.append(el('h3', { textContent: L(`Your remark on the ${NAME[0]}`, `ملاحظتك على ${NAME[1]}`) }), ks, tx, el('p', { className: 'fn', textContent: L('The address of this page is added. Your mail program opens; press Send there.', 'يُضاف عنوان هذه الصفحة تلقائيًا. سيفتح برنامج البريد لديك، واضغط إرسال هناك.') }), out,
    el('div', { className: 'fr' }, el('button', { type: 'button', className: 'gold', textContent: L('Open the message', 'افتح الرسالة'), onclick: () => { if (!need()) location.href = `mailto:${MAIL}?subject=${encodeURIComponent(`${NAME[0]}: ${kinds[kind]}`)}&body=${encodeURIComponent(text())}`; } }),
      el('button', { type: 'button', textContent: L('Copy the text', 'انسخ النص'), onclick: async () => { if (need()) return; try { await navigator.clipboard.writeText(text()); out.textContent = L(`Copied. Send it to ${MAIL}`, `تم النسخ. أرسله إلى ${MAIL}`); } catch { out.textContent = L(`Send it to ${MAIL}`, `أرسله إلى ${MAIL}`); } } }),
      el('button', { type: 'button', textContent: L('Close', 'إغلاق'), onclick: shut })),
    el('button', { type: 'button', className: 'ft', textContent: L('Show the short guide again', 'اعرض الجولة القصيرة مرة أخرى'), onclick: () => { shut(); tour(true); } }));
  d.addEventListener('close', () => d.remove()); d.addEventListener('keydown', (e) => e.stopPropagation()); document.body.append(d); d.showModal(); tx.focus();
}
function remarkKey() {
  const at = $('#themeBtn'); if (!at || $('#fbBtn')) return;
  const b = el('button', { id: 'fbBtn', className: 'icon', type: 'button', innerHTML: svg('<path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-7l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM8 9.500h8M8 13h5"/>') }), say = () => { b.title = L('Your remarks', 'ملاحظاتك'); b.setAttribute('aria-label', b.title); };
  b.onclick = remark; say(); at.before(b); new MutationObserver(say).observe(root, { attributes: true, attributeFilter: ['lang'] });
}

/* 3 first visit: lecture, picture or model, test */
const LES = ['#lesOpen', '#modTop [data-l=L]'], STEP = {
  site: ['[data-menu=organs]', 'See it in 3D', 'شوف النموذج', 'Bones, brain, organs and enlarged models: turn them, and touch a part to read its name.', 'العظام والمخ والأعضاء والنماذج المكبرة: لفّ النموذج، والمس أي جزء لتعرف اسمه.'],
  histology: ['[data-menu=micro]', 'Look down the microscope', 'شوف الشريحة', 'Light and electron micrographs and whole slides; show or hide the labels.', 'صور المجهر الضوئي والإلكتروني وشرائح كاملة، مع إظهار الأسماء أو إخفائها.'],
  embryology: ['[data-menu=three]', 'Watch it develop', 'شوف التطور', 'Real 3D embryos and animations, step by step.', 'أجنة حقيقية ثلاثية الأبعاد ورسوم متحركة خطوة بخطوة.'],
  radiology: ['[data-menu=images]', 'Read the images', 'شوف الأشعة', 'CT, MRI, X-ray and ultrasound with coloured, named structures.', 'مقطعية ورنين وأشعة سينية وموجات صوتية، بتراكيب ملوّنة ومسمّاة.'] }[AT];
const STEPS = () => [[LES.find((s) => $(s)), L('Choose a lecture', 'اختر محاضرة'), L('Short notes and tables, each topic beside its picture.', 'نقاط مختصرة وجداول، وكل موضوع بجانب صورته.')], [STEP[0], L(STEP[1], STEP[2]), L(STEP[3], STEP[4])], ['[data-menu=test]', L('Test yourself', 'اختبر نفسك'), L('Questions and clinical cases, each answer explained.', 'أسئلة وحالات سريرية، ولكل إجابة شرح.')]];
function tour(again) {
  $('#tourBox')?.remove(); let i = 0; const S = STEPS().filter((s) => s[0] && $(s[0])), box = el('div', { id: 'tourBox', dir: L('ltr', 'rtl') }), ring = el('div', { id: 'tourRing' }); box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', L('Short guide', 'جولة قصيرة'));
  const end = () => { put(`atlas.tour.${AT}`, '1'); box.remove(); ring.remove(); removeEventListener('resize', place); removeEventListener('hashchange', end); removeEventListener('keydown', key, true); };
  const key = (e) => { if (e.key === 'Escape') { e.stopImmediatePropagation(); end(); } };
  const place = () => { const r = $(S[i][0]).getBoundingClientRect(); ring.style.cssText = `left:${r.left - 4}px;top:${r.top - 4}px;width:${r.width + 8}px;height:${r.height + 8}px`; const w = box.offsetWidth; box.style.left = `${Math.max(10, Math.min(innerWidth - w - 10, r.left + r.width / 2 - w / 2))}px`; box.style.top = `${r.bottom + 14}px`; };
  const show = () => { const [, h, t] = S[i], last = i === S.length - 1; box.replaceChildren(el('small', { textContent: `${i + 1} / ${S.length}` }), el('b', { textContent: h }), el('p', { textContent: t }), el('div', {}, el('button', { type: 'button', className: 'gold', textContent: last ? L('Start', 'ابدأ') : L('Next', 'التالي'), onclick: () => { if (last) end(); else { i++; show(); } } }), ...(last ? [] : [el('button', { type: 'button', textContent: L('Skip', 'تخطّي'), onclick: end })]))); place(); box.querySelector('.gold').focus({ preventScroll: true }); };
  if (!S.length) return; document.body.append(ring, box); show(); addEventListener('resize', place); addEventListener('hashchange', end); addEventListener('keydown', key, true);
}

function start() { remarkKey(); sizeKey(); if (!$('#txtKey')) { const m = new MutationObserver(() => { sizeKey(); if ($('#txtKey')) m.disconnect(); }); m.observe(document.body, { childList: true, subtree: true }); } 
  if (!get(`atlas.tour.${AT}`) && location.hash.length < 2 && !/[?&]class=/.test(location.search)) { const h = setInterval(() => { if (!$('.top3d.mnu') || document.querySelector('dialog[open]')) return; clearInterval(h); setTimeout(() => { if (location.hash.length < 2) tour(); }, 1200); }, 400); } }
start();
