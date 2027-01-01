# -*- coding: utf-8 -*-
"""抓 App Store 官方 APP 图标（并发加速版），落到 assets/icons-app，并把 bookmarks.html 的图标换过去。
找不到可靠匹配时保留原来的黑白素材。
"""
import io, json, os, re, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

ROOT = r"C:\Users\Administrator\Documents\BaiduSyncdisk\Projects\Personal Website"
HTML = os.path.join(ROOT, "bookmarks.html")
OUTDIR = os.path.join(ROOT, "assets", "icons-app")
os.makedirs(OUTDIR, exist_ok=True)
CACHE = os.path.join(OUTDIR, "map.json")

PROXY = "http://127.0.0.1:7897"
op = urllib.request.build_opener(urllib.request.ProxyHandler({"http": PROXY, "https": PROXY}))
opd = urllib.request.build_opener(urllib.request.ProxyHandler({}))
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def get(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    last = None
    for o in (op, opd):
        try:
            with o.open(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last = e
    raise RuntimeError(str(last))


STRIP = ["后台", "工作台", "商家端", "商家中心", "卖家中心", "商家工作台", "客户平台", "专业号平台",
         "创作中心", "创作服务", "服务中心", "控制台", "学习中心", "规则中心", "开放平台", "内容平台",
         "平台", "中心", "助手", "文档", "手册", "白皮书", "指引", "供应链", "商城系统", "ERP",
         "网页版", "手机版", "客户端"]

OVERRIDE = {
    "抖店后台": "抖店", "抖店商家端": "抖店", "抖店学习中心": "抖店",
    "千牛卖家中心": "千牛", "千牛工作台": "千牛", "拼多多商家后台": "拼多多",
    "抖音电商罗盘": "抖音", "电商罗盘研究": "抖音", "抖音商家中心": "抖音", "抖音支付": "抖音",
    "抖音创作中心": "抖音", "抖音主页": "抖音", "抖音短剧工作台": "抖音", "直播数据大屏": "抖音",
    "西瓜创作中心": "西瓜视频", "巨量千川": "巨量千川", "巨量星图": "巨量星图",
    "淘宝规则中心": "淘宝", "淘宝直播": "淘宝", "淘宝光合平台": "淘宝", "淘宝热搜": "淘宝",
    "万相台无界": "淘宝", "光合平台白皮书": "淘宝", "万相台无界手册": "淘宝",
    "淘天 AIGI 图生视频": "淘宝", "淘宝鲁班智图": "淘宝",
    "京麦工作台": "京东", "京东智铺": "京东", "京东物流商家工作台": "京东",
    "微信公众平台": "微信公众平台", "视频号助手": "微信", "微信小店": "微信",
    "小红书客户平台": "小红书", "专业号平台": "小红书", "小红书 MCC": "小红书",
    "小红书创作服务": "小红书", "小红书蒲公英": "小红书", "小红书千帆推广": "小红书",
    "小红书聚光": "小红书", "小红书灵犀": "小红书", "小红书种草学": "小红书",
    "快手创作者服务": "快手", "哔哩哔哩创作中心": "哔哩哔哩", "腾讯内容开放平台": "腾讯视频",
    "头条号": "今日头条", "得物商家入驻": "得物",
    "聚水潭 ERP": "聚水潭", "聚水潭新手指引": "聚水潭", "聚水潭供应链": "聚水潭",
    "Cloudflare 控制台": "Cloudflare", "飞书文档": "飞书", "多维表格": "飞书",
    "飞书知识库·空间概览": "飞书", "飞书知识库·文档一": "飞书",
    "飞书知识库·文档二": "飞书", "飞书知识库·文档三": "飞书",
    "语雀·奢侈品": "语雀", "语雀·tcct": "语雀",
    "一刻相册": "一刻相册", "夸克网盘": "夸克", "iCloud（中国）": "iCloud",
    "Outlook 联系人": "Outlook", "Notion·chaos7": "Notion",
    "豆瓣读书": "豆瓣", "微信读书": "微信读书",
    "可灵文生图": "可灵", "哩布哩布 AI": "LiblibAI", "扣子 Coze": "扣子",
    "千问": "通义", "稿定在线PS": "稿定设计", "文心助手": "文心一言",
    "GitHub·Chaos726": "GitHub", "12306": "铁路12306", "国家电网": "网上国网",
    "国家中小学智慧教育平台": "智慧中小学", "DeepSeek": "DeepSeek", "Kimi": "Kimi",
    "小云雀": "小云雀", "火山引擎": "火山引擎", "智谱清言": "智谱清言",
    "腾讯元宝": "腾讯元宝", "剪映": "剪映", "即梦": "即梦", "豆包": "豆包",
    "爱奇艺": "爱奇艺", "腾讯视频": "腾讯视频", "优酷": "优酷", "QQ音乐": "QQ音乐",
    "网易云音乐": "网易云音乐", "BOSS直聘": "BOSS直聘", "前程无忧": "前程无忧",
    "天眼查": "天眼查", "企查查": "企查查", "百度网盘": "百度网盘",
    "企业微信": "企业微信", "钉钉": "钉钉", "小红书": "小红书", "抖音": "抖音",
    "哔哩哔哩": "哔哩哔哩", "微博": "微博", "今日头条": "今日头条",
    "高德地图": "高德地图", "滴滴出行": "滴滴出行", "随申办": "随申办",
    "上海人社": "上海人社", "上海公积金": "上海公积金", "支付宝": "支付宝",
    "微医": "微医", "健客": "健客", "上海教育": "上海教育",
    "中国大学MOOC": "中国大学MOOC", "学堂在线": "学堂在线", "网易云课堂": "网易云课堂",
    "知乎": "知乎", "百度": "百度", "Google": "Google", "YouTube": "YouTube",
    "Instagram": "Instagram", "DeepL": "DeepL", "Notion": "Notion", "WPS": "WPS",
    "飞书": "飞书", "腾讯云": "腾讯云", "淘宝": "淘宝", "京东": "京东",
}


def clean(name):
    if name in OVERRIDE:
        return OVERRIDE[name]
    q = name
    for s in STRIP:
        q = q.replace(s, "")
    q = re.sub(r"[·（(].*?[)）]?$", "", q).strip()
    return q or name


def lookup(term):
    url = ("https://itunes.apple.com/search?term=%s&country=cn&entity=software&limit=10"
           % urllib.parse.quote(term))
    try:
        data = json.loads(get(url, 12).decode("utf-8", "ignore"))
    except Exception:
        return None
    for r in (data.get("results") or []):
        tn = (r.get("trackName") or "").strip()
        if tn and term and (term in tn or (len(tn) >= 2 and tn in term)):
            return {"track": tn, "icon": r.get("artworkUrl512")}
    return None


html = open(HTML, encoding="utf-8").read()
card_re = re.compile(r'(<a class="card"[^>]*data-hay="([^"]*)"[^>]*>)(.*?)(</a>)', re.S)
name_re = re.compile(r'<span class="name">([^<]*)</span>')
icon_re = re.compile(r'<img class="ico"[^>]*>|<span class="ico-fb">[^<]*</span>')

cards = card_re.findall(html)
print("cards:", len(cards), flush=True)

jobs = []          # (head, hay, body, tail, name, term)
for head, hay, body, tail in cards:
    nm = name_re.search(body)
    name = (nm.group(1).strip() if nm else hay.split()[0])
    jobs.append((head, hay, body, tail, name, clean(name)))

cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
terms = sorted({t for *_, t in jobs if t and not cache.get(t)})
print("need lookup:", len(terms), flush=True)


def work(t):
    return t, lookup(t)


for rnd in range(3):
    todo = [t for t in terms if not cache.get(t)]
    if not todo:
        break
    print("round", rnd + 1, "todo", len(todo), flush=True)
    with ThreadPoolExecutor(max_workers=12) as ex:
        for i, (t, r) in enumerate(ex.map(work, todo), 1):
            if r or not cache.get(t):
                cache[t] = r
            if i % 20 == 0:
                print("lookup", i, "/", len(todo), flush=True)

json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def dl(entry, dst):
    if os.path.exists(dst):
        return True
    try:
        raw = get(entry["icon"], 20)
        im = Image.open(io.BytesIO(raw)).convert("RGB").resize((256, 256), Image.LANCZOS)
        im.save(dst)
        return True
    except Exception as e:
        print("dl fail", dst, type(e).__name__, flush=True)
        return False


hit = miss = 0
for n, (head, hay, body, tail, name, term) in enumerate(jobs, 1):
    entry = cache.get(term) if term else None
    dst = os.path.join(OUTDIR, "a%03d.png" % n)
    if not entry or not entry.get("icon"):
        if not os.path.exists(dst):
            miss += 1
            continue
    if not dl(entry, dst):
        miss += 1
        continue
    new_icon = ('<img class="ico" src="assets/icons-app/a%03d.png" alt="" loading="lazy" '
                'onerror="this.classList.add(\'noico\')">' % n)
    new_body = icon_re.sub(new_icon, body, count=1)
    if new_body != body:
        html = html.replace(head + body + tail, head + new_body + tail, 1)
        hit += 1

open(HTML, "w", encoding="utf-8").write(html)
print("app icons:", hit, "miss:", miss, flush=True)
