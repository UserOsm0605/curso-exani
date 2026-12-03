#!/usr/bin/env python3
"""Versión independiente del curso (sin Claude).

Genera:
  dist/                      sitio web listo para GitHub Pages u otro hosting estático:
                             funciona sin internet (service worker) y se puede instalar como app.
  out/curso-exani-web.zip    el mismo sitio comprimido.
  out/Curso-EXANI-II.html    un solo archivo con todo adentro, para abrirlo en una computadora sin internet.

Uso: python3 build.py && python3 build_sa.py [carpeta]   (por defecto: dist; para GitHub Pages: docs)
"""
import base64, hashlib, json, os, re, shutil, sys, zipfile
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'dist')
OUT = os.path.join(ROOT, 'out')
ASSETS = os.path.join(ROOT, 'sa_assets')

FONTS = [  # (archivo, familia, estilo, pesos)
    ('figtree-latin-wght-normal.woff2', 'Figtree', 'normal', '300 900'),
    ('figtree-latin-wght-italic.woff2', 'Figtree', 'italic', '300 900'),
    ('source-serif-4-latin-wght-normal.woff2', 'Source Serif 4', 'normal', '200 900'),
    ('source-serif-4-latin-wght-italic.woff2', 'Source Serif 4', 'italic', '200 900'),
]
URANGE = ('U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,'
          'U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')
ICONS = ['icon-192.png', 'icon-512.png', 'maskable-512.png', 'apple-touch-icon.png', 'favicon-32.png']


def font_css(url_for):
    return '\n'.join(
        f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};font-display:swap;"
        f"src:url({url_for(f)}) format('woff2');unicode-range:{URANGE}}}"
        for f, fam, st, w in FONTS)


def modules():
    return sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, 'content')) if f.endswith('.json'))


def base_html():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    gf = re.search(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*<link href="https://fonts\.googleapis\.com/[^"]+" rel="stylesheet">', s)
    assert gf, 'no encontré las fuentes de Google en index.html'
    s = s[:gf.start()] + '%%FONTS%%' + s[gf.end():]
    # perfil inicial neutro: el sitio es público
    s = s.replace("newProf({id:'shunashi',name:'Shunashi',", "newProf({id:'shunashi',name:'Aspirante',")
    return s


def build_web(html, stamp):
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, 'content'))
    os.makedirs(os.path.join(DIST, 'fonts'))
    os.makedirs(os.path.join(DIST, 'icons'))
    for m in modules():
        shutil.copy(os.path.join(ROOT, 'content', m + '.json'), os.path.join(DIST, 'content'))
    for f, *_ in FONTS:
        shutil.copy(os.path.join(ASSETS, 'fonts', f), os.path.join(DIST, 'fonts'))
    for f in os.listdir(os.path.join(ASSETS, 'fonts')):
        if f.startswith('LICENSE'):
            shutil.copy(os.path.join(ASSETS, 'fonts', f), os.path.join(DIST, 'fonts'))
    for f in ICONS:
        shutil.copy(os.path.join(ASSETS, 'icons', f), os.path.join(DIST, 'icons'))
    with open(os.path.join(DIST, 'fonts', 'fonts.css'), 'w', encoding='utf-8') as fh:
        fh.write(font_css(lambda f: f) + '\n')

    head = '\n'.join([
        '<meta name="description" content="Curso de preparación para el EXANI-II: lecciones, quizzes, simulacros y examen piloto. Funciona sin internet.">',
        '<meta name="theme-color" content="#1f2a66" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#0a0e29" media="(prefers-color-scheme: dark)">',
        '<link rel="manifest" href="manifest.webmanifest">',
        '<link rel="icon" type="image/png" href="icons/favicon-32.png">',
        '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">',
        '<meta name="apple-mobile-web-app-capable" content="yes">',
        '<meta name="mobile-web-app-capable" content="yes">',
        '<meta name="apple-mobile-web-app-title" content="EXANI-II">',
        '<link rel="stylesheet" href="fonts/fonts.css">',
        '<script>window.__SA=1;window.__bip=null;'
        "addEventListener('beforeinstallprompt',function(e){e.preventDefault();window.__bip=e});"
        "addEventListener('appinstalled',function(){window.__bip=null});"
        "if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'||location.hostname==='127.0.0.1'))"
        "addEventListener('load',function(){navigator.serviceWorker.register('sw.js').catch(function(){})});</script>",
    ])
    page = html.replace('%%FONTS%%', head)
    with open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(page)

    manifest = {
        'name': 'Curso EXANI-II', 'short_name': 'EXANI-II', 'lang': 'es-MX',
        'description': 'Preparación completa para el EXANI-II. Funciona sin internet.',
        'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'portrait',
        'background_color': '#1f2a66', 'theme_color': '#1f2a66',
        'icons': [
            {'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
    }
    with open(os.path.join(DIST, 'manifest.webmanifest'), 'w', encoding='utf-8') as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1)

    files = []
    for dp, _, fns in os.walk(DIST):
        for f in fns:
            rel = os.path.relpath(os.path.join(dp, f), DIST).replace(os.sep, '/')
            if not rel.startswith('fonts/LICENSE'):
                files.append(rel)
    files.sort()
    h = hashlib.sha256()
    for rel in files:
        h.update(rel.encode())
        h.update(open(os.path.join(DIST, rel), 'rb').read())
    ver = h.hexdigest()[:12]
    sw = f"""/* Curso EXANI-II · funciona sin internet · versión {stamp} */
const V='exani-{ver}';
const FILES=['./',{','.join(json.dumps(f) for f in files)}];
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('exani-')&&k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
 e.respondWith(caches.open(V).then(c=>c.match(r,{{ignoreSearch:true}}).then(hit=>hit||fetch(r).then(res=>{{if(res.ok&&res.type==='basic')c.put(r,res.clone());return res}}).catch(()=>r.mode==='navigate'?c.match('./'):Response.error()))))}});
"""
    with open(os.path.join(DIST, 'sw.js'), 'w', encoding='utf-8') as fh:
        fh.write(sw)
    open(os.path.join(DIST, '.nojekyll'), 'w').close()
    with open(os.path.join(DIST, 'README.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Curso EXANI-II\n\nCurso de preparación para el EXANI-II (lecciones, quizzes, simulacros y examen piloto).\n'
                 'Es una página estática: no usa cuentas ni servidores, guarda el avance en el dispositivo y funciona sin internet '
                 'después de abrirla una vez. Se puede instalar como app desde el navegador.\n\n'
                 f'Versión: {stamp}\n\nTipografías: Figtree y Source Serif 4, con licencia SIL Open Font License 1.1 (ver `fonts/`).\n')
    return files, ver


def build_single(html):
    os.makedirs(OUT, exist_ok=True)
    data = {}
    for m in modules():
        data[m] = json.load(open(os.path.join(ROOT, 'content', m + '.json'), encoding='utf-8'))
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    js = js.replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    b64 = lambda f: 'data:font/woff2;base64,' + base64.b64encode(open(os.path.join(ASSETS, 'fonts', f), 'rb').read()).decode()
    fav = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(ASSETS, 'icons', 'favicon-32.png'), 'rb').read()).decode()
    head = '\n'.join([
        f'<link rel="icon" type="image/png" href="{fav}">',
        '<style>' + font_css(b64) + '</style>',
        "<script>window.__SA='file';window.__EMBED=" + js + ";"
        "(function(){var E=window.__EMBED,f=window.fetch;window.fetch=function(u){var m=typeof u==='string'&&u.match(/^content\\/(\\w+)\\.json$/);"
        "if(m){return Promise.resolve(E[m[1]]?{ok:true,status:200,json:function(){return Promise.resolve(E[m[1]])}}:{ok:false,status:404})}"
        "return f?f.apply(this,arguments):Promise.reject(new Error('sin red'))}})();</script>",
    ])
    page = html.replace('%%FONTS%%', head)
    path = os.path.join(OUT, 'Curso-EXANI-II.html')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(page)
    return path


def main():
    stamp = datetime.now(timezone(timedelta(hours=-6))).strftime('%Y-%m-%d %H:%M')
    html = base_html()
    files, ver = build_web(html, stamp)
    os.makedirs(OUT, exist_ok=True)
    zp = os.path.join(OUT, 'curso-exani-web.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        for dp, _, fns in os.walk(DIST):
            for f in fns:
                full = os.path.join(dp, f)
                z.write(full, os.path.relpath(full, DIST))
    single = build_single(html)
    size = lambda p: f'{os.path.getsize(p)/1024:.0f} KB'
    print(f'sitio: {len(files)} archivos en {os.path.relpath(DIST, ROOT)}/ · versión {ver} · zip {size(zp)}')
    print(f'archivo único: {single} · {size(single)}')


if __name__ == '__main__':
    main()
