// (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* The drop-down menus of the top bar, the same file in the four atlases. The sections stay ordinary buttons of the page (hidden here);
   a menu lists them with their pictures, names and counts, and a click in the menu presses the section's own button. */
const W = {                                            // en fr es pt de ar zh ja ko hi it tr vi
  test: ['Test yourself', 'Testez-vous', 'Ponte a prueba', 'Teste-se', 'Teste dich', 'اختبر نفسك', '自我测试', '自己テスト', '스스로 평가', 'स्वयं परखें', 'Mettiti alla prova', 'Kendini sına', 'Tự kiểm tra'],
  more: ['More topics', 'Autres sujets', 'Más temas', 'Mais temas', 'Weitere Themen', 'مواضيع إضافية', '更多主题', 'その他', '더 보기', 'अन्य विषय', 'Altri temi', 'Diğer konular', 'Chủ đề khác'],
  bones: ['Bones', 'Os', 'Huesos', 'Ossos', 'Knochen', 'العظام', '骨骼', '骨', '뼈', 'अस्थियाँ', 'Ossa', 'Kemikler', 'Xương'],
  brain: ['Brain & tracts', 'Cerveau et voies', 'Encéfalo y tractos', 'Encéfalo e tratos', 'Gehirn & Bahnen', 'المخ والمسارات', '脑与传导束', '脳と伝導路', '뇌와 전도로', 'मस्तिष्क व पथ', 'Encefalo e vie', 'Beyin ve yollar', 'Não và đường dẫn truyền'],
  three: ['3D & animations', '3D et animations', '3D y animaciones', '3D e animações', '3D & Animationen', '3D وتحريك', '3D与动画', '3Dと動画', '3D와 애니메이션', '3D व एनिमेशन', '3D e animazioni', '3D ve animasyon', '3D và hoạt hình'],
  micro: ['Microscope', 'Microscope', 'Microscopio', 'Microscópio', 'Mikroskop', 'المجهر', '显微镜', '顕微鏡', '현미경', 'सूक्ष्मदर्शी', 'Microscopio', 'Mikroskop', 'Kính hiển vi'],
  tools: ['Tools', 'Outils', 'Herramientas', 'Ferramentas', 'Werkzeuge', 'أدوات', '工具', 'ツール', '도구', 'उपकरण', 'Strumenti', 'Araçlar', 'Công cụ'],
  images: ['Images', 'Images', 'Imágenes', 'Imagens', 'Bilder', 'الصور', '影像', '画像', '영상', 'छवियाँ', 'Immagini', 'Görüntüler', 'Hình ảnh'],
};
const LG = ['en', 'fr', 'es', 'pt', 'de', 'ar', 'zh', 'ja', 'ko', 'hi', 'it', 'tr', 'vi'], root = document.documentElement;
const word = (k) => W[k][Math.max(0, LG.indexOf((root.lang || 'en').slice(0, 2)))];
const I = {
  test: '<circle cx="12" cy="12" r="9"/><path d="M9.2 9.3a2.900 2.900 0 1 1 4.200 2.600c-.9.5-1.400 1-1.400 2M12 17.200v.1"/>',
  more: '<rect x="4" y="4" width="6.500" height="6.500" rx="1.800"/><rect x="13.500" y="4" width="6.500" height="6.500" rx="1.800"/><rect x="4" y="13.500" width="6.500" height="6.500" rx="1.800"/><path d="M16.800 13.500v7M13.300 17h7"/>',
  bones: '<path d="M7.500 4.500a2.300 2.300 0 0 0-3 3 2.300 2.300 0 0 0 2.500 2.300l7.200 7.200a2.300 2.300 0 0 0 2.300 2.500 2.300 2.300 0 0 0 3-3 2.300 2.300 0 0 0-2.500-2.300L9.800 7a2.300 2.300 0 0 0-2.300-2.500z"/>',
  brain: '<path d="M12 5.500C10.500 3 6.500 3.500 6 6.500 3.500 7 3 10 4.500 11.500 3 13.500 4 16.500 6.500 17c.8 2.700 4.300 3 5.500.8 1.200 2.200 4.700 1.900 5.500-.8 2.500-.5 3.500-3.500 2-5.500C21 10 20.500 7 18 6.500 17.500 3.500 13.500 3 12 5.500zM12 5.500v12.300"/>',
  three: '<path d="M12 3 20.500 7.500v9L12 21l-8.500-4.500v-9zM12 12v9M3.500 7.500 12 12l8.500-4.500"/>',
  micro: '<path d="M6 20h12M9 20a7 7 0 0 0 5-12M8 15h6M10.500 3.500l3.500 2-4 7-3.500-2z"/>',
  tools: '<path d="M14.500 6.500a4 4 0 0 1 5-3.800l-2.500 2.500 1.800 1.800 2.500-2.500a4 4 0 0 1-5.300 4.800L8 17.300A2.200 2.200 0 1 1 4.900 14.200z"/>',
  images: '<rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="12" cy="12" r="4.500"/><path d="M12 7.500v9"/>',
};
const mo = (...k) => k.map((x) => `#moreMenu [data-k=${x}]`);
const SETS = {
  site: ['#tabExplore', '#lesOpen', ['bones', 'gar', mo('skel', 'plate', 'attach')], ['brain', 'ame', mo('brain', 'cbl', 'stem', 'real', 'tract', 'figs')], ['test', 'tea', ['#goQb', '#goCs', '#tabQuiz', ...mo('ospe'), '#testBtn']], ['more', 'sap', ['#modBtn', '#tabGal', '#secBtn', '#skinBtn', '#guideBtn', ...mo('move', 'flow', 'xray', 'library', 'path', 'cubes')]]],
  embryology: ['#goHome', '#lesOpen', ['three', 'sap', ['#go3d', '#goAn']], ['test', 'tea', ['#goQb', '#goCs']]],
  histology: ['#goHome', '#lesOpen', ['micro', 'gar', ['#goLm', '#goEm', '#goWs']], '#goM3', ['test', 'tea', ['#goQb', '#goCs', '#goOs']]],
  radiology: [['images', 'sap', ['#modTop [data-m=ct]', '#modTop [data-m=mr]', '#modTop [data-m=xr]', '#modTop [data-f=x]', '#modTop [data-f=u]', '#modTop [data-l=S]']], '#modTop [data-l=L]', ['test', 'tea', ['#modTop [data-l=Q]', '#modTop [data-l=C]']]],
};
const bar = document.querySelector('.top3d'), set = SETS[root.dataset.atlas] || [], q = (s) => document.querySelector(s), groups = [];
const box = document.createElement('div'); box.id = 'topMenu'; box.hidden = true; box.setAttribute('role', 'menu'); document.body.append(box);
let open = null;
function shut(focus) { if (!open) return; const b = open.btn; open = null; box.hidden = true; b.setAttribute('aria-expanded', 'false'); if (focus) b.focus(); }
function show(g) {
  if (open === g) return shut(); shut(); open = g; g.btn.setAttribute('aria-expanded', 'true');
  box.replaceChildren(...g.items.map(q).filter((e) => e && !e.matches('[data-off]')).map((e) => {
    const b = document.createElement('button'), s = e.querySelector('span'), sm = e.querySelector('small'), n = e.querySelector('i')?.textContent.trim(); b.type = 'button'; b.setAttribute('role', 'menuitem');
    const cls = [...e.classList].find((c) => /^(emr|gar|sap|ame|tea|cop|oli|ind)$/.test(c)); b.className = `tmi ${cls || g.cls}${e.classList.contains('on') ? ' on' : ''}`;
    b.append(e.querySelector('svg').cloneNode(true)); const w = document.createElement('span'), t = document.createElement('b'); t.textContent = (s.querySelector('b') || s).textContent; w.append(t); if (sm?.textContent) { const x = document.createElement('small'); x.textContent = sm.textContent; w.append(x); } b.append(w);
    if (n) { const c = document.createElement('i'); c.textContent = n; b.append(c); } b.onclick = (ev) => { ev.stopPropagation(); shut(); e.click(); }; return b;
  }));
  box.hidden = false; box.classList.toggle('two', box.children.length > 6); const r = g.btn.getBoundingClientRect(), w = box.offsetWidth, rtl = root.dir === 'rtl';
  box.style.top = r.bottom + 6 + 'px'; box.style.maxHeight = innerHeight - r.bottom - 14 + 'px'; box.style.left = Math.max(8, Math.min(innerWidth - w - 8, rtl ? r.right - w : r.left)) + 'px';
}
function names() { for (const g of groups) { const w = word(g.key), s = g.btn.querySelector('span'); if (s.textContent !== w) s.textContent = w; } }
function lit() { for (const g of groups) { const on = g.items.some((s) => q(s)?.classList.contains('on')); if (on !== g.btn.classList.contains('on')) g.btn.classList.toggle('on', on); } }
if (bar && set.length) {
  bar.classList.remove('six', 'many', 'nine', 'five', 'rsix'); bar.classList.add('mnu');
  const keep = [];
  for (const s of set) {
    if (typeof s === 'string') { const e = q(s); if (e) keep.push(e); continue; }
    const [key, cls, items] = s, btn = document.createElement('button'); if (!items.some(q)) continue;
    btn.type = 'button'; btn.className = `b3d ${cls} mn`; btn.setAttribute('aria-haspopup', 'menu'); btn.setAttribute('aria-expanded', 'false'); btn.dataset.menu = key; btn.innerHTML = `<svg viewBox="0 0 24 24">${I[key]}</svg><span></span><svg class="cv" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>`;
    const g = { key, cls, items, btn }; groups.push(g); btn.onclick = (e) => { e.stopPropagation(); show(g); }; keep.push(btn);
  }
  for (const e of [...bar.children]) if (!keep.includes(e)) e.classList.add('inm');
  bar.prepend(...keep); names(); lit();
  const col = q('#sceneBar.vert');                     // the tools beside the picture: one menu
  if (col && q('#sliceBtn')) { const btn = document.createElement('button'); btn.type = 'button'; btn.id = 'toolBtn'; btn.className = 'cmpBtn mn'; btn.setAttribute('aria-haspopup', 'menu'); btn.setAttribute('aria-expanded', 'false'); btn.innerHTML = `<svg viewBox="0 0 24 24">${I.tools}</svg><span></span><svg class="cv" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>`; const g = { key: 'tools', cls: 'ind', items: ['#sliceBtn', '#disBtn', '#cmpBtn'], btn }; groups.push(g); btn.onclick = (e) => { e.stopPropagation(); show(g); }; q('#sliceBtn').before(btn); for (const s of [...g.items, '#testBtn']) q(s)?.classList.add('inm'); names(); lit(); new MutationObserver(lit).observe(col, { subtree: true, attributes: true, attributeFilter: ['class'] }); }
  new MutationObserver(lit).observe(bar, { subtree: true, attributes: true, attributeFilter: ['class'] });
  new MutationObserver(() => { shut(); names(); }).observe(root, { attributes: true, attributeFilter: ['lang'] });
  addEventListener('click', (e) => { if (open && !box.contains(e.target)) shut(); }); addEventListener('resize', () => shut()); addEventListener('hashchange', () => shut());
  addEventListener('keydown', (e) => {
    if (!open) return; const L = [...box.children], at = L.indexOf(document.activeElement);
    if (e.key === 'Escape') { shut(true); e.stopImmediatePropagation(); e.preventDefault(); } else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); e.stopImmediatePropagation(); L[(at + (e.key === 'ArrowDown' ? 1 : -1) + L.length) % L.length].focus(); } else if (e.key === 'Tab') shut();
  }, true);
}
