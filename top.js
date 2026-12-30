/* The search button of the shared top bar: opens the panel of this atlas and puts the cursor in its search field. */
const $ = (s) => document.querySelector(s);
function find() {
  const q = $('#hSearch'), vis = () => { const r = q.getBoundingClientRect(); return r.width > 0 && document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2) === q; };
  $('#side').classList.remove('closed');
  if (!vis()) { $('#goHome').click(); $('#side').classList.remove('closed'); }
  setTimeout(() => { q.scrollIntoView({ block: 'nearest' }); q.focus(); q.select(); }, 60);
}
$('#topFind').onclick = find;
addEventListener('keydown', (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); find(); } });
