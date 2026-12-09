#!/usr/bin/env python3
"""Build the lazy-cat-scenes static site: copy 40 scene images and generate
wedding.html, family.html, index.html. No external resources at all."""
import os, shutil

SRC = os.path.expanduser("~/workspace/goals/7/files")
DST = os.path.expanduser("~/workspace/goals/7/lazy-cat-scenes")
IMG = os.path.join(DST, "images")
os.makedirs(IMG, exist_ok=True)

WEDDING = [
    (1, "白纱花园", "media-generation-wedding-sample-couple-0-d885de53-9052-4ca3-92bd-f205c799ef61.webp"),
    (2, "中式秀禾", "media-generation-wedding-same-xiuhe-0-478cb605-37b9-46da-880e-d95480fdd883.webp"),
    (3, "西式教堂", "media-generation-wedding-same-church-0-52238e32-9894-4eb8-89b4-42a64c185da2.webp"),
    (4, "海边", "media-generation-wedding-same-seaside-0-11cf69dc-da7c-4f15-b1de-fef86e0b6c3a.webp"),
    (5, "旗袍", "media-generation-wedding-same-qipao-0-c770c0b2-9dd9-4630-b382-142dbcc9ae1b.webp"),
    (6, "户外草坪", "media-generation-wedding-same-lawn-0-a80b522c-b077-4126-8faf-b960423e98ec.webp"),
    (7, "晚礼服夜景", "media-generation-wedding-same-evening-0-8619e835-3c09-4ae8-a1ef-e33e31a18aa6.webp"),
    (8, "复古胶片", "media-generation-wedding-same-vintage-0-e88d463a-2c28-4c07-b8e3-33b5140296ec.webp"),
    (9, "森林森系", "media-generation-wedding-scene-forest-0-3520dea7-51d1-4844-9faa-268553e2747b.webp"),
    (10, "雪山", "media-generation-wedding-scene-snow-0-655083c1-4548-400f-aa5e-2976812bf99d.webp"),
    (11, "沙漠", "media-generation-wedding-scene-desert-0-d66bb9bd-a0a1-4bbc-b033-50c93d17d125.webp"),
    (12, "水乡古镇", "media-generation-wedding-scene-watertown-0-497c2f00-5264-450e-ab01-160b3b60a92b.webp"),
    (13, "汉服宫廷", "media-generation-wedding-scene-hanfu-0-8758811d-617e-49e7-bbb1-e473336a8b8f.webp"),
    (14, "民国风", "media-generation-wedding-scene-minguo-0-253a36a8-8357-42d4-aa10-e447bcce131b.webp"),
    (15, "草原", "media-generation-wedding-scene-grassland-0-873ebcce-fdf6-4cc1-9696-a7c56faa4929.webp"),
    (16, "星空", "media-generation-wedding-scene-starry-0-2ee4ed7f-08b3-453e-922c-3aeb1eaa5af0.webp"),
    (17, "摩天轮", "media-generation-wedding-scene-ferris-0-d7c213e4-57ca-475f-b1b3-46101540ab59.webp"),
    (18, "咖啡馆", "media-generation-wedding-scene-cafe-0-5c9c8196-ce1b-4580-af95-b62a5473b2f3.webp"),
    (19, "图书馆", "media-generation-wedding-scene-library-0-dee1c90e-83f9-4670-bfbe-d7b0e57fbd8d.webp"),
    (20, "樱花", "media-generation-wedding-scene-cherry-0-52cead9c-d36c-44e9-a16b-cc8f6d31a0a9.webp"),
]

FAMILY = [
    (1, "亲子公园", "media-generation-family-sample-parent-child-0-c9710c25-0b19-4cae-91c7-ecfa7e20e37e.webp"),
    (2, "街拍旅行", "media-generation-lifestyle-sample-street-0-556fc8a1-0c02-4c79-97b7-4fb4783ef6f5.webp"),
    (3, "居家日常", "media-generation-family-scene-home-0-2c2f4d63-0770-433c-9007-09e86a4d6a43.webp"),
    (4, "生日", "media-generation-family-scene-birthday-0-3fc9d730-62e6-4141-b444-c73411588007.webp"),
    (5, "户外野餐", "media-generation-family-scene-picnic-0-50bf7172-fd51-4c41-802d-ebe771a7d105.webp"),
    (6, "复古胶片", "media-generation-family-scene-vintage-0-60a221f1-825d-4181-a17b-a7ef51c81bed.webp"),
    (7, "海边", "media-generation-family-scene-beach-0-2675b8e4-c593-4b75-9914-ed9cd4a43969.webp"),
    (8, "运动", "media-generation-family-scene-sport-0-4ce6c64a-705f-4ca3-9b67-c1f9fe710352.webp"),
    (9, "节日", "media-generation-family-scene-festive-0-245a32e7-f131-4b2e-adcf-bb8a375266d0.webp"),
    (10, "校园", "media-generation-family-scene-campus-0-61a09bf9-95a5-43e7-90be-8ad3f09c0931.webp"),
    (11, "田野农场", "media-generation-family-scene-farm-0-bd926d5a-97ac-4ee0-b9e2-485abc7058c3.webp"),
    (12, "动物园", "media-generation-family-scene-zoo-0-22e1c4f9-f38f-401f-b34f-488f3b2044a7.webp"),
    (13, "游乐场", "media-generation-family-scene-playground-0-cfe2bf32-5b0f-4f74-a035-354ad2e80666.webp"),
    (14, "露营", "media-generation-family-scene-camping-0-1ad6a1bd-01fc-45b4-b4a9-62413376a1c2.webp"),
    (15, "雪地", "media-generation-family-scene-snow-0-4424de3f-93c7-42d7-84a6-e4f9b2c97e75.webp"),
    (16, "童话", "media-generation-family-scene-fairytale-0-9c10e2b9-01c6-49ff-b575-07d00682d3a2.webp"),
    (17, "客厅阅读", "media-generation-family-scene-reading-0-01916483-6c72-4286-935a-0fb5b33d3241.webp"),
    (18, "湖边", "media-generation-family-scene-lake-0-b2989ff3-320f-44c0-a84b-68763b4f5f9c.webp"),
    (19, "城市夜景", "media-generation-family-scene-citynight-0-5ee4039a-1e3a-47eb-ba3a-11c6e7afa8c6.webp"),
    (20, "汉服古风", "media-generation-family-scene-hanfu-0-7d86ba18-fd41-4ce3-af35-3f78ff521a96.webp"),
]

CSS = """*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;background:#faf7f2;color:#333;max-width:720px;margin:0 auto;padding:0 12px 40px}
header{padding:20px 4px 8px;text-align:center}
h1{font-size:22px;line-height:1.4}
.sub{margin-top:6px;font-size:14px;color:#888}
.tip{margin:12px 0 16px;padding:10px 14px;background:#fff7e6;border:1px solid #f0d9a0;border-radius:10px;font-size:14px;line-height:1.6;color:#7a5a1d}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
figure{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 1px 4px rgba(0,0,0,.08)}
figure img{width:100%;aspect-ratio:3/4;object-fit:cover;display:block;background:#eee}
figcaption{padding:8px 10px;font-size:14px;line-height:1.5}
figcaption b{color:#c0392b}
footer{margin-top:24px;text-align:center;font-size:13px;color:#aaa}
footer a{color:#888}
"""

def page(title, sub, tip, items, prefix, other_page, other_label):
    cards = []
    for num, name, src in items:
        short = f"{prefix}{num:02d}.webp"
        shutil.copyfile(os.path.join(SRC, src), os.path.join(IMG, short))
        cards.append(
            f'<figure><img src="images/{short}" alt="{num}号 {name}" loading="lazy" decoding="async">'
            f"<figcaption><b>{num}号</b> {name}</figcaption></figure>"
        )
    body = "\n".join(cards)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
<header><h1>{title}</h1><p class="sub">{sub}</p></header>
<p class="tip">{tip}</p>
<div class="grid">
{body}
</div>
<footer><p>选好后把编号发给客服，比如“3号、7号”。<br><a href="{other_page}">{other_label}</a> · <a href="index.html">返回首页</a></p></footer>
</body>
</html>
"""

wedding = page(
    "婚纱照 · 20组场景",
    "给照片做婚纱照，499元30张精修",
    "下面是 20 组场景示例图，选好喜欢的，把编号发给客服。成品按您提供的照片制作，效果自然真实。",
    WEDDING, "w", "family.html", "亲子/生活照场景 →",
)
family = page(
    "亲子/生活照 · 20组场景",
    "给照片做亲子照、生活照写真，100元10张精修",
    "下面是 20 组场景示例图，选好喜欢的，把编号发给客服。成品按您提供的照片制作，效果自然真实。",
    FAMILY, "f", "wedding.html", "婚纱照场景 →",
)

with open(os.path.join(DST, "wedding.html"), "w", encoding="utf-8") as f:
    f.write(wedding)
with open(os.path.join(DST, "family.html"), "w", encoding="utf-8") as f:
    f.write(family)

index = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>懒喵工作室 · 场景选图</title>
<style>%%CSS%%
a.card{display:block;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 1px 4px rgba(0,0,0,.08);text-decoration:none;color:#333;margin-bottom:12px}
a.card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
a.card div{padding:12px 14px;font-size:16px;line-height:1.5}
a.card span{color:#888;font-size:14px}
</style>
</head>
<body>
<header><h1>懒喵工作室 · 场景选图</h1><p class="sub">选好场景，把编号发给客服</p></header>
<a class="card" href="wedding.html"><img src="images/w01.webp" alt="婚纱照场景"><div>婚纱照 · 20组场景<br><span>499元30张精修</span></div></a>
<a class="card" href="family.html"><img src="images/f01.webp" alt="亲子生活照场景"><div>亲子/生活照 · 20组场景<br><span>100元10张精修</span></div></a>
<footer><p>图片为场景示例，成品按您提供的照片制作。</p></footer>
</body>
</html>
""".replace("%%CSS%%", CSS)
with open(os.path.join(DST, "index.html"), "w", encoding="utf-8") as f:
    f.write(index)

# sanity: count files
imgs = sorted(os.listdir(IMG))
print("images:", len(imgs))
print("wedding.html bytes:", len(wedding))
print("family.html bytes:", len(family))
print("index.html bytes:", len(index))
