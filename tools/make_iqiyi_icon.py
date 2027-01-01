from PIL import Image

SRC = r"C:\Users\Administrator\AppData\Local\Doubao\User Data\ClipboardTemp\91816c8d-8940-4eaf-a145-47a84f09813f.png"
OUT = r"C:\Users\Administrator\Documents\BaiduSyncdisk\Projects\Personal Website\assets\icon-iqiyi.png"

im = Image.open(SRC).convert("RGB")
w, h = im.size
px = im.load()

# 找出绿色字迹范围（亮度高于底色的像素）
mask = Image.new("L", (w, h), 0)
mp = mask.load()
for y in range(h):
    for x in range(w):
        if max(px[x, y]) > 60:
            mp[x, y] = 255

bbox = mask.getbbox()
if bbox:
    im = im.crop(bbox)
gw, gh = im.size

# 放到黑色正方形画布上（底色与黑圆一致），字迹横向铺满 92%
side = int(gw / 0.92)
if side < int(gh / 0.42):
    side = int(gh / 0.42)
canvas = Image.new("RGB", (side, side), (29, 29, 31))
canvas.paste(im, ((side - gw) // 2, (side - gh) // 2))
canvas = canvas.resize((256, 256), Image.LANCZOS)
canvas.save(OUT)
print("saved", canvas.size, "glyph", (gw, gh))
