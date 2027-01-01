/* Keeps what the student has opened, the lecture pages and the questions for use without internet (sw.js). (c) Prof. Hesham N. Mustafa */
const ar = () => document.documentElement.lang === 'ar';
if ('serviceWorker' in navigator && window.top === window.self && /^https?:$/.test(location.protocol)) {
  const pill = document.createElement('div'); pill.setAttribute('role', 'status'); pill.hidden = navigator.onLine;
  pill.style.cssText = 'position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:9999;padding:7px 16px;border-radius:99px;background:#e7c98f;color:#111;font:600 14px/1.4 system-ui,Arial,sans-serif;pointer-events:none;max-width:90vw;text-align:center';
  const paint = () => { pill.hidden = navigator.onLine; pill.textContent = navigator.onLine ? '' : ar() ? 'لا يوجد اتصال: يظهر المحتوى المحفوظ فقط' : 'No connection: only saved content is shown'; };
  document.body.appendChild(pill); addEventListener('online', paint); addEventListener('offline', paint); paint();
  navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready).then(async (reg) => {
    await new Promise((r) => (document.readyState === 'complete' ? r() : addEventListener('load', r, { once: true })));
    await new Promise((r) => setTimeout(r, 4000));                      // the page itself comes first
    const urls = [location.pathname, ...performance.getEntriesByType('resource').map((e) => e.name)];
    if (!navigator.connection?.saveData) {
      try { const x = new DOMParser().parseFromString(await (await fetch('sitemap.xml')).text(), 'text/xml'); for (const l of x.querySelectorAll('loc')) urls.push(new URL(l.textContent).pathname); urls.push('lectures/pages.css'); } catch { /* no list */ }
      for (const m of document.querySelectorAll('meta[name="offline"]')) urls.push(...m.content.split(' '));
    }
    reg.active?.postMessage({ keep: [...new Set(urls.map((u) => new URL(u, location.href).href))] });
  }).catch((e) => console.warn('offline', e.message));
}
