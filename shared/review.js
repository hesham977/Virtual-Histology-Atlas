/* Spaced review of the questions (Leitner boxes), the same file in the four atlases. (c) Prof. Hesham N. Mustafa
   Each answered question gets the day on which it is asked again: a wrong one tomorrow, a right one after 3, 7, 16, 35 and 90 days.
   Kept in this browser only, one list for each atlas: id -> [box, day]. */
export const PAGE = document.documentElement.dataset.atlas || 'site';
const KEY = 'atlas.review.' + PAGE, GAP = [1, 3, 7, 16, 35, 90];
const day = () => Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };

/* to be called once for every answer; questions inside a case have no id and are only counted */
export function graded(id, set, ok) {
  if (id != null) {
    const all = read(), old = all[id], now = day();
    if (!ok) all[id] = [0, now + GAP[0]];
    else if (!old) all[id] = [1, now + GAP[1]];
    else if (old[1] <= now) { const b = Math.min(old[0] + 1, GAP.length - 1); all[id] = [b, now + GAP[b]]; }   // right before its day: no change
    try { localStorage.setItem(KEY, JSON.stringify(all)); } catch { /* storage blocked */ }
  }
  dispatchEvent(new CustomEvent('atlas:graded', { detail: { set: String(set || 'other'), ok: !!ok } }));
}
/* ids to ask today, the longest overdue first */
export function due() { const now = day(); return Object.entries(read()).filter(([, v]) => v[1] <= now).sort((a, b) => a[1][1] - b[1][1]).map(([k]) => k); }

/* a button after the start button of the question bank, shown only when something is due */
export function reviewButton(after, start) {
  const b = document.createElement('button'); b.type = 'button'; b.id = 'qbDue'; b.className = after.className; b.style.marginTop = '8px'; after.after(b);
  const paint = () => { const n = due().length; b.hidden = !n; b.textContent = document.documentElement.lang === 'ar' ? `مراجعة اليوم (${n})` : `Review due today (${n})`; };
  b.onclick = start; paint();
  addEventListener('atlas:graded', paint); document.addEventListener('visibilitychange', paint);
  new MutationObserver(paint).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
}
