# -*- coding: utf-8 -*-
"""bookmarks.html 站点图标 -> 黑圆底用的白色图形（本地 PNG）。
规则：
- 外链 favicon：下载 -> 亮度转白色剪影 -> 裁方 -> 160px
- 若图形几乎为空（覆盖率 <2%）-> 换成首字字标
- 若图形过实（覆盖率 >55%）-> 反相成镂空轮廓，避免大块白饼
- data-URI SVG：去掉彩色方块底，只留白色图形
"""
import io, os, re, urllib.parse, urllib.request
from PIL import Image

ROOT = r"C:\Users\Administrator\Documents\BaiduSyncdisk\Projects\Personal Website"
HTML = os.path.join(ROOT, "bookmarks.html")
OUTDIR = os.path.join(ROOT, "assets", "icons-bw")
os.makedirs(OUTDIR, exist_ok=True)

PROXY = "http://127.0.0.1:7897"
opener_proxy = urllib.request.build_opener(
    urllib.request.ProxyHandler({"http": PROXY, "https": PROXY}))
opener_direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
        "Accept": "image/avif,image/webp,image/png,image/*,*/*;q=0.8",
    })
    for op in (opener_proxy, opener_direct):
        try:
            with op.open(req, timeout=15) as r:
                return r.read()
        except Exception:
            continue
    raise RuntimeError("download failed")


def white_ink(im):
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    edge = []
    step = max(1, w // 12)
    for x in range(0, w, step):
        edge += [px[x, 0], px[x, h - 1]]
    for y in range(0, h, step):
        edge += [px[0, y], px[w - 1, y]]
    bg_lum = sum(max(p[0], p[1], p[2]) for p in edge) / max(1, len(edge))
    invert_src = bg_lum > 150

    alpha = Image.new("L", (w, h), 0)
    ap = alpha.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 24:
                continue
            lum = int(0.299 * r + 0.587 * g + 0.114 * b)
            v = 255 - lum if invert_src else lum
            v = 0 if v < 46 else (255 if v > 96 else int((v - 46) * 255 / 50))
            ap[x, y] = v

    bbox = alpha.getbbox()
    if not bbox:
        return None
    alpha = alpha.crop(bbox)
    gw, gh = alpha.size
    if not gw or not gh:
        return None

    hist = alpha.histogram()
    total = gw * gh
    coverage = sum(i * n for i, n in enumerate(hist)) / 255.0 / total
    if coverage < 0.02:
        return None
    if coverage > 0.55:
        # 太实：反相成镂空轮廓（保持平滑，不硬切）
        inv = alpha.point(lambda v: 255 - v)
        iv = sum(i * n for i, n in enumerate(inv.histogram())) / 255.0 / (gw * gh)
        if iv >= 0.12:
            alpha = inv

    bbox2 = alpha.getbbox()
    if bbox2:
        alpha = alpha.crop(bbox2)
        gw, gh = alpha.size

    glyph = Image.new("RGBA", (gw, gh), (250, 250, 252, 0))
    glyph.putalpha(alpha)
    side = max(gw, gh)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.alpha_composite(glyph, ((side - gw) // 2, (side - gh) // 2))
    return canvas.resize((160, 160), Image.LANCZOS)


def svg_strip_bg(data_uri):
    raw = data_uri[len("data:image/svg+xml,"):]
    svg = urllib.parse.unquote(raw)
    svg = svg.replace("&#x27;", "'").replace("&quot;", '"')
    new = re.sub(r"<rect\s+width=['\"]32['\"]\s+height=['\"]32['\"][^>]*/>", "", svg, count=1)
    if new == svg:
        return None
    return "data:image/svg+xml," + urllib.parse.quote(new, safe="/:;=,'() ")


html = open(HTML, encoding="utf-8").read()
img_re = re.compile(r'<img class="ico"[^>]*?src="([^"]+)"[^>]*>')
name_re = re.compile(r'<span class="name">([^<]*)</span>')

resolved = {}   # src -> html snippet replacement info
order = []
for m in img_re.finditer(html):
    src = m.group(1)
    if src in resolved:
        continue
    order.append(src)
    resolved[src] = None

ok = letter = fail = 0
for i, src in enumerate(order):
    if src.startswith("data:image/svg+xml,"):
        try:
            new = svg_strip_bg(src)
            resolved[src] = ("url", new) if new else ("letter", None)
            ok += 1
        except Exception:
            resolved[src] = ("url", src)
            fail += 1
        continue
    if not src.startswith("http"):
        resolved[src] = ("url", src)
        fail += 1
        continue
    name = "i%03d.png" % i
    dst = os.path.join(OUTDIR, name)
    try:
        if not os.path.exists(dst):
            data = fetch(src)
            im = Image.open(io.BytesIO(data))
            if getattr(im, "n_frames", 1) > 1:
                im.seek(0)
            canvas = white_ink(im)
            if canvas is None:
                resolved[src] = ("letter", None)
                letter += 1
                continue
            canvas.save(dst)
        resolved[src] = ("url", "assets/icons-bw/" + name)
        ok += 1
    except Exception as e:
        print("fail", src[:60], type(e).__name__)
        resolved[src] = ("letter", None)
        fail += 1

# 重建 HTML
def repl(m):
    src = m.group(1)
    kind, val = resolved.get(src, ("url", src))
    if kind == "url":
        return '<img class="ico" src="%s" alt="" loading="lazy" onerror="this.classList.add(\'noico\')">' % val
    tail = html[m.end():m.end() + 400]
    nm = name_re.search(tail)
    ch = (nm.group(1).strip()[0] if nm and nm.group(1).strip() else "·")
    return '<span class="ico-fb">%s</span>' % ch

html = img_re.sub(repl, html)
open(HTML, "w", encoding="utf-8").write(html)
print("ok", ok, "letter", letter, "fail", fail)
