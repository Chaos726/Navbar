from PIL import Image, ImageDraw
import shutil, os

ROOT = r"C:\Users\Administrator\Documents\BaiduSyncdisk\Projects\Personal Website\assets"
SRC = r"C:\Users\Administrator\AppData\Local\Doubao\User Data\ClipboardTemp\91816c8d-8940-4eaf-a145-47a84f09813f.png"

# 1) 原图存档
shutil.copyfile(SRC, os.path.join(ROOT, "icon-iqiyi-source.png"))

# 2) 256x256 设计模板（黑底 + 安全区参考线）
S = 256
im = Image.new("RGB", (S, S), (29, 29, 31))
d = ImageDraw.Draw(im)
vis = round(36 / 54 * S)            # 实际可见区域 = 36px，占 256 的 171px
off = (S - vis) // 2
d.rectangle([off, off, S - off - 1, S - off - 1], outline=(255, 255, 255, 60))
pad = round(S * 0.08)
d.rectangle([pad, pad, S - pad - 1, S - pad - 1], outline=(255, 255, 255, 110))
d.ellipse([0, 0, S - 1, S - 1], outline=(255, 255, 255, 40))
im.save(os.path.join(ROOT, "icon-template-256.png"))
print("ok", vis, off, pad)
