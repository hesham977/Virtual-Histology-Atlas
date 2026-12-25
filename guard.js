// If another website shows this atlas inside a frame, open the real page instead, or show a link to it. (c) Prof. Hesham N. Mustafa
(function () {
  if (window.top === window.self) return;
  try { if (window.top.location.origin === window.location.origin) return; } catch (e) { /* a different website */ }
  var url = window.location.origin + window.location.pathname, name = document.title || 'Atlas';
  window.stop();
  var d = document, b = d.createElement('body'), box = d.createElement('div');
  b.style.cssText = 'margin:0;min-height:100vh;display:grid;place-items:center;background:#111317;color:#f2f2f2;font:16px/1.6 system-ui,Segoe UI,Arial,sans-serif;text-align:center';
  function add(tag, text, css) { var e = d.createElement(tag); e.textContent = text; e.style.cssText = css; box.appendChild(e); return e; }
  add('h1', name, 'font-size:24px;margin:0 0 4px'); add('p', 'Prof. Hesham N. Mustafa', 'margin:0 0 14px;color:#e7c06a');
  add('p', 'This atlas opens only on its own website.', 'margin:0'); add('p', 'هذا الأطلس يعمل على موقعه الأصلي فقط.', 'margin:0 0 18px').dir = 'rtl';
  var a = add('a', 'Open the atlas · افتح الأطلس', 'display:inline-block;padding:10px 22px;border-radius:12px;background:#e7c06a;color:#111;font-weight:700;text-decoration:none');
  a.href = url; a.target = '_top'; a.rel = 'noopener';
  b.appendChild(box); if (d.body) d.body.replaceWith(b); else d.documentElement.appendChild(b);
  try { window.top.location.href = url; } catch (e) { /* the browser did not allow it: the link stays */ }
})();
