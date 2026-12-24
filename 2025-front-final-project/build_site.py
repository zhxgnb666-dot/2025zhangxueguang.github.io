# -*- coding: utf-8 -*-
"""Turn the JS-rendered vivo.com.cn DOM into a static local site.

- strips all <script>/preload/noscript
- downloads every image/font to assets/, rewrites references to local paths
- neutralises inline entrance-animation state (transform / opacity)
- removes the 142-image mega menu panel (replaced by CSS hover menu)
"""
import os, re, sys, json, hashlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from lxml import html as LH, etree

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, 'assets')
IMG_DIR = os.path.join(ASSETS, 'img')
CSS_DIR = os.path.join(ASSETS, 'css')
FONT_DIR = os.path.join(ASSETS, 'fonts')
for d in (IMG_DIR, FONT_DIR):
    os.makedirs(d, exist_ok=True)

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36')
CSS_FILES = ['entry.css', 'default.css', 'index.css', 'header.css', 'vicon.css']
CSS_SRC = {
    'entry.css':   'https://portalstatic-cn.vivo.com/_nuxt/entry.B834TZnp.css',
    'default.css': 'https://portalstatic-cn.vivo.com/_nuxt/default.65LdwTmY.css',
    'index.css':   'https://portalstatic-cn.vivo.com/_nuxt/index.CZHXRpkL.css',
    'header.css':  'https://asia-exstatic.vivoglobal.com/static/bus/include/cn-header/dist/css/index_854906c.css',
    'vicon.css':   'https://asia-exstatic.vivoglobal.com/static/bus/common/css/vicon_eb95211.css',
}
IMG_EXT = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg', '.avif', '.bmp'}

_dl_cache = {}
def download(url, dest_dir):
    """Download url into dest_dir, return filename. Cached per url."""
    if url in _dl_cache:
        return _dl_cache[url]
    path = urllib.parse.urlparse(url).path
    base = os.path.basename(path) or 'file'
    base = urllib.parse.unquote(base)
    name, ext = os.path.splitext(base)
    ext = ext.lower()
    if ext not in IMG_EXT and ext not in ('.ttf', '.woff', '.woff2', '.eot'):
        ext = '.jpg'
    safe = re.sub(r'[^A-Za-z0-9._-]', '_', name)[:60] or 'f'
    fname = safe + ext
    target = os.path.join(dest_dir, fname)
    if os.path.exists(target) and os.path.getsize(target) > 0:
        _dl_cache[url] = fname
        return fname
    req = urllib.request.Request(url, headers={'User-Agent': UA,
                                               'Referer': 'https://www.vivo.com.cn/'})
    try:
        data = urllib.request.urlopen(req, timeout=45).read()
    except Exception as e:
        print('  ! fail', url[:90], e)
        _dl_cache[url] = None
        return None
    if not data:
        _dl_cache[url] = None
        return None
    # avoid collision of same basename from different dirs
    if os.path.exists(target) and os.path.getsize(target) != len(data):
        fname = '%s_%s%s' % (safe, hashlib.md5(url.encode()).hexdigest()[:6], ext)
        target = os.path.join(dest_dir, fname)
    with open(target, 'wb') as f:
        f.write(data)
    _dl_cache[url] = fname
    return fname


def norm(url, base='https://www.vivo.com.cn/'):
    if not url:
        return None
    url = url.strip().strip('"\'')
    if url.startswith('//'):
        return 'https:' + url
    if url.startswith('http'):
        return url
    if url.startswith('data:') or url.startswith('blob:'):
        return None
    return urllib.parse.urljoin(base, url)


def first_srcset(url):
    if not url:
        return None
    part = url.split(',')[0].strip()
    return part.split(' ')[0]


# ---------------------------------------------------------------- CSS rewrite
def rewrite_css():
    css_urls = {}
    for name, src in CSS_SRC.items():
        local = os.path.join(CSS_DIR, name)
        if not os.path.exists(local) or os.path.getsize(local) < 1000:
            f = download(src, CSS_DIR)
            if f and f != name:
                os.replace(os.path.join(CSS_DIR, f), local)
        css_urls[name] = src

    jobs = []
    for name in CSS_FILES:
        local = os.path.join(CSS_DIR, name)
        if not os.path.exists(local):
            print('missing css', name)
            continue
        text = open(local, encoding='utf-8', errors='replace').read()
        # find url() tokens that are not data:
        for m in re.finditer(r'url\(([^)]*)\)', text):
            raw = m.group(1).strip().strip('"\'')
            if raw.startswith('data:'):
                continue
            absu = norm(raw, CSS_SRC[name])
            if not absu:
                continue
            is_font = re.search(r'\.(ttf|woff2?|eot|svg)(\?|#|$)', absu, re.I)
            jobs.append((name, raw, absu, bool(is_font)))

    # dedupe by absolute url
    uniq = {}
    for name, raw, absu, is_font in jobs:
        uniq.setdefault(absu, (is_font, []))

    def work(item):
        absu, (is_font, _) = item
        return absu, download(absu, FONT_DIR if is_font else IMG_DIR)

    with ThreadPoolExecutor(12) as ex:
        res = dict(ex.map(work, list(uniq.items())))
    print('css assets:', sum(1 for v in res.values() if v), '/', len(res))

    for name in CSS_FILES:
        local = os.path.join(CSS_DIR, name)
        if not os.path.exists(local):
            continue
        text = open(local, encoding='utf-8', errors='replace').read()

        def repl(m):
            raw = m.group(1).strip().strip('"\'')
            if raw.startswith('data:'):
                return m.group(0)
            absu = norm(raw, CSS_SRC[name])
            f = res.get(absu)
            if not f:
                return m.group(0)
            folder = 'fonts' if re.search(r'\.(ttf|woff2?|eot|svg)(\?|#|$)', absu, re.I) else 'img'
            tail = ''
            if '#' in raw:
                tail = '#' + raw.split('#', 1)[1]
            return 'url(../%s/%s%s)' % (folder, f, tail)

        out = re.sub(r'url\(([^)]*)\)', repl, text)
        open(local, 'w', encoding='utf-8').write(out)
    print('css rewritten')


# ---------------------------------------------------------------- HTML build
def build():
    for cand in ('_src/d1920.html', 'd1920.html', '_src/rendered.html', 'rendered.html'):
        if os.path.exists(os.path.join(ROOT, cand)):
            src = cand
            break
    else:
        raise SystemExit('need a DOM dump: _src/d1920.html')
    raw = open(os.path.join(ROOT, src), encoding='utf-8', errors='replace').read()
    print('source:', src)
    doc = LH.document_fromstring(raw)
    print('parsed, imgs:', len(doc.xpath('//img')))

    def drop(expr):
        for el in doc.xpath(expr):
            el.drop_tree()

    # 1. strip JS & friends
    for bad in doc.xpath('//script|//noscript|//canvas|//iframe'):
        bad.drop_tree()
    for link in doc.xpath('//link'):
        rel = (link.get('rel') or '').lower()
        if rel in ('preload', 'modulepreload', 'prefetch', 'preconnect', 'dns-prefetch'):
            link.drop_tree()
    drop('//*[@id="teleports"]')
    # mega menu panels (142 imgs) + wap duplicate page nav panels
    drop("//div[contains(@class,'vp-head-menu-series')]")
    drop("//div[contains(@class,'vp-head-products-mask')]")
    # js-only search overlay (its svg sprite is gone, so it renders huge glyphs)
    drop("//div[contains(@class,'vp-head-search-wrap')]")

    # 2. rewrite stylesheet links to local
    for link in doc.xpath('//link[@rel="stylesheet"]'):
        href = link.get('href') or ''
        name = None
        for n, s in CSS_SRC.items():
            if href and (href.split('?')[0].endswith(s.split('/')[-1])):
                name = n
        if name:
            link.set('href', 'assets/css/' + name)
        else:
            link.drop_tree()
    # keep inline <style> but they may hold remote url() -> handled below

    # 2b. CORS-sensitive attributes break css/img over file://
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        for a in ('crossorigin', 'integrity', 'referrerpolicy'):
            if el.get(a) is not None:
                del el.attrib[a]

    # 2c. root rem base: the real site pins this on desktop
    doc.getroottree().getroot().set('style', 'font-size: 71.1111px;')

    # 3. neutralise inline animation state, drop handlers
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        st = el.get('style')
        if st and any(a.startswith('data-animate') for a in el.attrib):
            st2 = re.sub(r'(transform|opacity|translate|visibility)\s*:[^;]*;?', '', st)
            st2 = st2.strip()
            if st2:
                el.set('style', st2)
            else:
                del el.attrib['style']
        for a in list(el.attrib):
            if a.startswith('on'):
                del el.attrib[a]

    # 4. collect image urls
    # <source srcset> would still fetch remote webp/avif variants: hoist its
    # children (the <img>) then drop the element.
    for src_el in reversed(doc.xpath('//source')):
        parent = src_el.getparent()
        if parent is None:
            continue
        idx = parent.index(src_el)
        for child in list(src_el):
            parent.insert(idx, child)
            idx += 1
        src_el.drop_tree()

    jobs = []           # (element, localfilename)
    imgs = doc.xpath('//img')
    for el in imgs:
        url = None
        for attr in ('data-src', 'data-original', 'src'):
            v = el.get(attr)
            if v and not v.strip().startswith('data:'):
                url = v
                break
        if not url:
            url = first_srcset(el.get('srcset') or el.get('data-srcset'))
        if not url:
            continue
        absu = norm(url)
        if not absu:
            continue
        jobs.append((el, absu))

    uniq = sorted(set(u for _, u in jobs))
    print('unique images:', len(uniq))
    with ThreadPoolExecutor(16) as ex:
        mapping = dict(zip(uniq, ex.map(lambda u: download(u, IMG_DIR), uniq)))
    print('downloaded:', sum(1 for v in mapping.values() if v))

    for el, absu in jobs:
        f = mapping.get(absu)
        if not f:
            continue
        el.set('src', 'assets/img/' + f)
        for attr in ('srcset', 'data-srcset', 'data-src', 'data-original', 'loading'):
            if el.get(attr) is not None:
                del el.attrib[attr]
        # keep width/height for aspect ratio

    # inline background-image
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        st = el.get('style') or ''
        if 'url(' not in st:
            continue
        def brepl(m):
            raw = m.group(1).strip().strip('"\'')
            absu = norm(raw)
            f = mapping.get(absu) if absu else None
            if not f:
                return m.group(0)
            return 'url(assets/img/%s)' % f
        el.set('style', re.sub(r'url\(([^)]*)\)', brepl, st))

    # 5. head fixes
    head = doc.find('.//head')
    for tag in head.xpath('./title|./link[@rel="icon"]|./link[@rel="shortcut icon"]'):
        pass
    for el in head.xpath('./meta[translate(@http-equiv,"UPPER","upper")="CONTENT-SECURITY-POLICY"]'):
        el.drop_tree()

    # add custom css at the end of head + charset first
    if not head.xpath('./meta[@charset]'):
        cs = etree.SubElement(head, 'meta')
        cs.set('charset', 'utf-8')
        head.insert(0, cs)
    cl = etree.SubElement(head, 'link')
    cl.set('rel', 'stylesheet')
    cl.set('href', 'assets/css/custom.css')

    # 5b. make the back-to-top control work without javascript
    for el in doc.xpath("//div[contains(@class,'back-top')]"):
        el.tag = 'a'
        el.set('href', '#top')
        el.set('aria-label', '返回顶部')
    body = doc.find('.//body')
    if body is not None and not body.get('id'):
        body.set('id', 'top')

    # 6. serialize
    out = LH.tostring(doc, encoding='unicode', method='html', doctype='<!DOCTYPE html>')
    out = out.replace('\r', '')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(out)
    print('wrote index.html', len(out), 'chars')


if __name__ == '__main__':
    rewrite_css()
    build()
    print('done')
