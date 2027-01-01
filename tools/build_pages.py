#!/usr/bin/env python3
"""Build the static lecture pages, sitemap, web app manifest, share card and head tags of an atlas.

Run from anywhere after the lecture data change:   python3 tools/build_pages.py
Needs Python 3.8+; Pillow only to draw icons/app-*.png and icons/share.png (skipped if they exist).
The same file works in all four atlases. Running it again gives the same result.
"""
import html, json, re, shutil, sys
from datetime import date
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
HOST = 'https://hesham977.github.io/'
ATLASES = {
    'Anatomy-Atlas': ('3D Anatomy Atlas', 'Anatomy', 'Human anatomy'),
    'Virtual-Histology-Atlas': ('Virtual Histology Atlas', 'Histology', 'Histology'),
    'Virtual-Embryology-Atlas': ('Virtual Embryology Atlas', 'Embryology', 'Human embryology'),
    'Virtual-Radiology-Atlas': ('Virtual Radiology Atlas', 'Radiology', 'Radiological anatomy'),
}
AUTHOR = {'@type': 'Person', 'name': 'Prof. Hesham N. Mustafa', 'identifier': 'https://orcid.org/0000-0003-1188-2187'}


def which():
    for k in ATLASES:
        if f'{HOST}{k}/LICENSE' in (ROOT / 'index.html').read_text('utf-8'):
            return k
    sys.exit('index.html of a known atlas not found in ' + str(ROOT))


KEY = which()
NAME, SHORT, SUBJECT = ATLASES[KEY]
BASE = f'{HOST}{KEY}/'
OUT = ROOT / 'lectures'
load = lambda p: json.loads((ROOT / p).read_text('utf-8'))
esc = lambda x: html.escape(str(x), quote=True)
rich = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', esc(x))
plain = lambda x: re.sub(r'\*\*(.+?)\*\*', r'\1', str(x))
slug = lambda x: re.sub(r'[^a-z0-9]+', '-', x.lower()).strip('-')


def lectures():
    """[{file, title, group, topics: [(topic, address in the atlas)]}] in teaching order"""
    out = []
    if KEY == 'Anatomy-Atlas':
        for m in load('data-les/index.json'):
            for l, L in enumerate(load(f"data-les/{m['id']}.json")['lectures'], 1):
                out.append(dict(file=f"{m['id']}-{l}-{slug(L['t'])}.html", title=L['t'], group=m['t'],
                                topics=[(q, f"#lecture={m['id']}.{l}.{i}") for i, q in enumerate(L['topics'], 1)]))
    elif KEY == 'Virtual-Radiology-Atlas':
        for l, L in enumerate(load('data/learn.json')['L'], 1):
            out.append(dict(file=f"{l}-{slug(L['t'])}.html", title=L['t'], group='',
                            topics=[(q, f'#lecture={l}.{i}') for i, q in enumerate(L['T'], 1)]))
    else:
        for m in load('data-les/index.json'):
            d = load(f"data-les/{m['id']}.json")
            out.append(dict(file=f"{m['k']}-{slug(d['t'])}.html", title=d['t'], group='',
                            topics=[(q, f"#lecture={m['k']}.{i}") for i, q in enumerate(d['topics'], 1)]))
    return out


def tables(tb):
    if not tb:
        return ''
    many = tb if isinstance(tb[0][0], list) else [tb]
    row = lambda r, c: '<tr>' + ''.join(f'<{c}>{rich(x)}</{c}>' for x in r) + '</tr>'
    return ''.join('<div class="tw"><table><thead>' + row(t[0], 'th') + '</thead><tbody>'
                   + ''.join(row(r, 'td') for r in t[1:]) + '</tbody></table></div>' for t in many)


def topic(q, addr, n):
    h = f'<section id="t{n}"><h2>{esc(q["t"])}</h2>'
    if q.get('n'):
        h += '<ul>' + ''.join(f'<li>{rich(x)}</li>' for x in q['n']) + '</ul>'
    h += tables(q.get('tb'))
    if q.get('cl'):
        h += '<div class="cl"><b>Clinical</b><ul>' + ''.join(f'<li>{rich(x)}</li>' for x in q['cl']) + '</ul></div>'
    return h + f'<p><a class="go" href="../{addr}">Open in the atlas<span class="vh">: {esc(q["t"])}</span></a></p></section>'


CSS = '''*{box-sizing:border-box}body{margin:0;background:#111317;color:#ececec;font:17px/1.65 system-ui,"Segoe UI",Arial,sans-serif}
a{color:#e7c98f}header,main,footer{max-width:860px;margin:auto;padding:16px 20px}header{display:flex;flex-wrap:wrap;gap:6px 18px;border-bottom:1px solid #2c3038}
h1{font-size:30px;line-height:1.25;margin:14px 0 6px}h2{font-size:21px;line-height:1.35;margin:0 0 8px}.sub{color:#b9bec8;margin:0 0 18px}
section{padding:20px 0;border-top:1px solid #2c3038}ul,ol{padding-left:22px}li{margin:5px 0;overflow-wrap:anywhere}.toc{columns:2 300px;font-size:16px}.toc li{break-inside:avoid}
.tw{overflow-x:auto;margin:12px 0}table{border-collapse:collapse;width:100%;font-size:15.5px}th,td{border:1px solid #363b45;padding:7px 10px;text-align:left;vertical-align:top}th{background:#1d2027}
.cl{background:#1d2027;border-left:3px solid #e7c98f;padding:10px 16px;margin:12px 0}.cl ul{margin:4px 0}
.go{display:inline-block;padding:7px 16px;border-radius:10px;background:#e7c98f;color:#111;font-weight:650;text-decoration:none}
.pn{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;padding:20px 0;border-top:1px solid #2c3038}footer{color:#b9bec8;font-size:14.5px;border-top:1px solid #2c3038}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}:focus-visible{outline:3px solid #6ea8ff;outline-offset:2px}
@media(prefers-color-scheme:light){body{background:#fff;color:#1b1d22}a{color:#7a5510}.sub,footer{color:#555b66}th,.cl{background:#f4f2ec}header,section,.pn,footer,th,td{border-color:#dcdcdc}.go{background:#7a5510;color:#fff}}
'''


def social(title, desc, url, kind):
    m = [('og:type', kind), ('og:site_name', NAME), ('og:title', title), ('og:description', desc), ('og:url', url),
         ('og:image', BASE + 'icons/share.png'), ('og:image:width', 1200), ('og:image:height', 630), ('og:image:alt', NAME)]
    return [f'<link rel="canonical" href="{url}">'] + [f'<meta property="{k}" content="{esc(v)}">' for k, v in m] \
        + ['<meta name="twitter:card" content="summary_large_image">']


def page(title, desc, url, body, data):
    ld = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    others = ' · '.join(f'<a href="{HOST}{k}/lectures/">{v[1]}</a>' for k, v in ATLASES.items() if k != KEY)
    head = '\n'.join(social(title, desc, url, 'article'))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | {NAME}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Prof. Hesham N. Mustafa">
<meta name="tdm-reservation" content="1">
<link rel="license" href="../LICENSE">
<link rel="icon" href="../icons/app-192.png">
<link rel="stylesheet" href="pages.css">
{head}
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header><a href="../"><b>{NAME}</b></a><a href="./">All lectures</a></header>
<main>
{body}
</main>
<footer><p>Companion atlases: {others}</p>
<p>© 2026 Prof. Hesham N. Mustafa. <b>Original scientific content: all rights reserved.</b> Free to use on this website for personal study. Any copying, re-hosting, modification, sale or AI training use needs prior written permission. See <a href="../LICENSE">LICENSE</a>. For education; not a diagnostic tool.</p></footer>
</body>
</html>
'''


def cut(s, n=155):
    return s if len(s) <= n else s[:n - 1].rsplit(' ', 1)[0].rstrip(',;:. ') + '…'


def learning(title, desc, url, **more):
    return {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': title, 'description': desc, 'url': url,
            'inLanguage': 'en', 'isAccessibleForFree': True, 'learningResourceType': 'Lecture notes',
            'educationalLevel': 'Undergraduate medical and dental education', 'about': SUBJECT, 'author': AUTHOR,
            'copyrightHolder': AUTHOR, 'license': BASE + 'LICENSE', 'isPartOf': {'@type': 'WebSite', 'name': NAME, 'url': BASE}, **more}


def write_pages():
    LS = lectures()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / 'pages.css').write_text(CSS, 'utf-8')
    seen = [L['title'] for L in LS]
    for L in LS:      # the same lecture title in two regions: add the region
        if L['group'] and seen.count(L['title']) > 1:
            L['title'] += f" ({L['group'].lower()})"
    for i, L in enumerate(LS):
        names = [plain(q['t']) for q, _ in L['topics']]
        title, url = L['title'], f"{BASE}lectures/{L['file']}"
        desc = cut(f"{title}: {', '.join(names)}.")
        link = lambda j, a: f'<a href="{LS[j]["file"]}">{a.format(esc(LS[j]["title"]))}</a>' if 0 <= j < len(LS) else '<span></span>'
        body = f'<h1>{esc(title)}</h1>\n<p class="sub">{esc(L["group"] + " · " if L["group"] else "")}{len(names)} topics, each linked to its pictures and models in the atlas</p>\n' \
            + '<nav aria-label="Topics"><ol class="toc">' + ''.join(f'<li><a href="#t{n}">{esc(x)}</a></li>' for n, x in enumerate(names, 1)) + '</ol></nav>\n' \
            + '\n'.join(topic(q, a, n) for n, (q, a) in enumerate(L['topics'], 1)) \
            + f'\n<nav class="pn" aria-label="Lectures">{link(i - 1, "‹ {}")}{link(i + 1, "{} ›")}</nav>'
        (OUT / L['file']).write_text(page(f'{title}: {SHORT.lower()} lecture notes', desc, url, body, learning(title, desc, url, teaches=names)), 'utf-8')
    body, last = f'<h1>{SHORT} lectures</h1>\n<p class="sub">{len(LS)} lectures, {sum(len(L["topics"]) for L in LS)} topics</p>\n', None
    for L in LS:
        if L['group'] != last or last is None:
            body += ('</ol>' if last is not None else '') + (f'<h2>{esc(L["group"])}</h2>' if L['group'] else '') + '<ol>'
            last = L['group']
        body += f'<li><a href="{L["file"]}">{esc(L["title"])}</a></li>'
    desc = cut(f'Free {SHORT.lower()} lecture notes for medical and dental students: {len(LS)} lectures linked to the pictures and models of the {NAME}.')
    (OUT / 'index.html').write_text(page(f'{SHORT} lectures', desc, BASE + 'lectures/', body + '</ol>', learning(f'{SHORT} lectures', desc, BASE + 'lectures/')), 'utf-8')
    return LS


def write_sitemap(LS):
    day = date.today().isoformat()
    urls = [BASE, BASE + 'lectures/'] + [f"{BASE}lectures/{L['file']}" for L in LS]
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{u}</loc><lastmod>{day}</lastmod></url>\n' for u in urls) + '</urlset>\n', 'utf-8')


def write_icons():
    ic = ROOT / 'icons'
    ic.mkdir(exist_ok=True)
    if all((ic / n).exists() for n in ('app-192.png', 'app-512.png', 'share.png')):
        return
    from PIL import Image, ImageDraw, ImageFont

    def mark(px):   # the sign of the atlas (the same drawing as the tab icon), drawn large and made smaller
        s = 1024 / 32
        im = Image.new('RGB', (1024, 1024), '#161719')
        d = ImageDraw.Draw(im)
        p = lambda v: 16 * s + (v - 16) * s * .8      # kept inside the safe area of round icons
        d.line([p(9), p(23), p(23), p(9)], fill='#e7c98f', width=int(3.2 * s * .8))
        for x, y in ((8, 21), (11, 24), (21, 8), (24, 11)):
            r = 2.6 * s * .8
            d.ellipse([p(x) - r, p(y) - r, p(x) + r, p(y) + r], fill='#e7c98f')
        return im.resize((px, px), Image.LANCZOS)
    for px in (192, 512):
        mark(px).save(ic / f'app-{px}.png', optimize=True)

    def font(px, bold):
        for f in (('DejaVuSans-Bold.ttf', 'arialbd.ttf') if bold else ('DejaVuSans.ttf', 'arial.ttf')):
            try:
                return ImageFont.truetype(f, px)
            except OSError:
                pass
        return ImageFont.load_default(px)
    im = Image.new('RGB', (1200, 630), '#161719')
    im.paste(mark(220), (80, 90))
    d = ImageDraw.Draw(im)
    d.text((90, 340), NAME, font=font(68, True), fill='#ffffff')
    d.text((90, 440), 'Free and interactive, for medical and dental students', font=font(32, False), fill='#c9cdd5')
    d.text((90, 510), 'Prof. Hesham N. Mustafa', font=font(32, False), fill='#e7c98f')
    im.save(ic / 'share.png', optimize=True)


def write_manifest(desc):
    (ROOT / 'app.webmanifest').write_text(json.dumps({
        'name': NAME, 'short_name': SHORT, 'description': desc, 'id': f'/{KEY}/', 'start_url': './', 'scope': './', 'display': 'standalone',
        'background_color': '#161719', 'theme_color': '#161719', 'categories': ['education', 'medical'],
        'icons': [{'src': f'icons/app-{p}.png', 'sizes': f'{p}x{p}', 'type': 'image/png', 'purpose': u} for p in (192, 512) for u in ('any', 'maskable')]},
        indent=1, ensure_ascii=False) + '\n', 'utf-8')


def patch_index():
    f = ROOT / 'index.html'
    raw = f.read_bytes().decode('utf-8')
    nl = '\r\n' if '\r\n' in raw else '\n'
    s = re.sub(r'<!-- pages:head -->.*?<!-- /pages:head -->\r?\n', '', raw, flags=re.S)
    s = re.sub(r'[ \t]*<p class="lecpages">.*?</p>\r?\n', '', s)
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s)[1])
    tags = ['<!-- pages:head -->'] + social(NAME, desc, BASE, 'website') + ['<link rel="manifest" href="app.webmanifest">',
            '<link rel="apple-touch-icon" href="icons/app-192.png">', '<meta name="theme-color" content="#161719">', '<!-- /pages:head -->']
    s = s.replace('</head>', nl.join(tags) + nl + '</head>', 1)
    if 'manifest-src' not in s:
        s = s.replace("font-src 'self';", "font-src 'self'; manifest-src 'self';", 1)
    i = s.rindex('</footer>')
    i = s.rindex('\n', 0, i) + 1
    s = s[:i] + '    <p class="lecpages"><a href="lectures/">Lecture notes as plain pages</a></p>' + nl + s[i:]
    f.write_bytes(s.encode('utf-8'))
    return desc


if __name__ == '__main__':
    LS = write_pages()
    write_sitemap(LS)
    write_icons()
    write_manifest(patch_index())
    print(f'{NAME}: {len(LS)} lectures, {sum(len(L["topics"]) for L in LS)} topics')
