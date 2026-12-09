#!/usr/bin/env python3
"""Build the wedding promo download page: copy 9 promo images and generate
wedding-promo.html. No external resources at all. Does not touch
wedding.html / family.html / index.html."""
import os, shutil

SRC = os.path.expanduser("~/workspace/goals/7/files")
DST = os.path.expanduser("~/workspace/goals/7/lazy-cat-scenes")
IMG = os.path.join(DST, "images")

PROMO = [
    (1, "9宫格", "wedding-promo-9grid.webp"),
    (2, "4宫格", "wedding-promo-4grid.webp"),
    (3, "Vera Wang风", "media-generation-wedding-brand-verawang-0-c785e972-270d-4e9d-9a68-460a674eac91.webp"),
    (4, "Elie Saab风", "media-generation-wedding-brand-eliesaab-0-87f88706-6ebc-41ce-a67b-6381dc78d294.webp"),
    (5, "Oscar de la Renta风", "media-generation-wedding-brand-oscar-0-3ce3c706-bc9d-4ccf-a25f-34b61a4d1ff5.webp"),
    (6, "Dior风", "media-generation-wedding-brand-dior-0-411921cb-6935-40a6-aed5-6e189917f51e.webp"),
    (7, "Chanel风", "media-generation-wedding-brand-chanel-0-0a2870c0-7956-4a64-b8eb-47a51fcf609d.webp"),
    (8, "Valentino风", "media-generation-wedding-brand-valentino-0-9c351665-823a-4a79-a201-804626030fe6.webp"),
    (9, "Zuhair Murad风", "media-generation-wedding-brand-zuhair-0-77ea1c0f-4887-4be6-8bf3-8a833985231a.webp"),
]

CSS = """*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;background:#faf7f2;color:#333;max-width:720px;margin:0 auto;padding:0 12px 40px}
header{padding:20px 4px 8px;text-align:center}
h1{font-size:22px;line-height:1.4}
.sub{margin-top:6px;font-size:14px;color:#888}
.tip{margin:12px 0 16px;padding:10px 14px;background:#fff7e6;border:1px solid #f0d9a0;border-radius:10px;font-size:14px;line-height:1.6;color:#7a5a1d}
figure{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 1px 4px rgba(0,0,0,.08);margin-bottom:16px}
figure img{width:100%;height:auto;display:block;background:#eee}
figcaption{padding:10px 12px;font-size:15px;line-height:1.5}
figcaption b{color:#c0392b}
footer{margin-top:24px;text-align:center;font-size:13px;color:#aaa}
footer a{color:#888}
"""

cards = []
for num, name, src in PROMO:
    short = f"p{num:02d}.webp"
    shutil.copyfile(os.path.join(SRC, src), os.path.join(IMG, short))
    cards.append(
        f'<figure><img src="images/{short}" alt="第{num}张 {name}" loading="lazy" decoding="async">'
        f"<figcaption><b>第{num}张</b> {name}</figcaption></figure>"
    )
body = "\n".join(cards)

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>婚纱宣传图（上传用）</title>
<style>{CSS}</style>
</head>
<body>
<header><h1>婚纱宣传图（上传用）</h1><p class="sub">给照片做婚纱照，499元30张精修</p></header>
<p class="tip">按顺序上传到婚纱链接：第1张9宫格，第2张4宫格，后面7张大牌风；价格和描述不用动。长按图片保存到手机，再到闲鱼App里上传。</p>
{body}
<footer><p>共9张图，按上面顺序上传即可。</p></footer>
</body>
</html>
"""

with open(os.path.join(DST, "wedding-promo.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("promo images copied:", [f"p{n:02d}.webp" for n, _, _ in PROMO])
print("wedding-promo.html bytes:", len(html))
