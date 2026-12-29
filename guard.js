// If another website shows this atlas inside a frame, open the real page instead, or show a link to it (framed.html). (c) Prof. Hesham N. Mustafa
(function () {
  if (window.top === window.self) return;
  try { if (window.top.location.origin === window.location.origin) return; } catch (e) { /* a different website */ }
  try { window.top.location.href = window.location.origin + window.location.pathname; } catch (e) { /* the browser did not allow it */ }
  window.location.replace('framed.html');
})();
/* the page is shown once its language and direction are set, so nothing jumps; if the scripts are late it is shown anyway */
document.documentElement.classList.add('boot', 'load'); setTimeout(function () { document.documentElement.classList.remove('boot'); }, 2500); setTimeout(function () { document.documentElement.classList.remove('load'); }, 9000);
