import re, json
html = open('weidian_dump_iphone.html', encoding='utf-8').read()

res = {}
res['title'] = re.findall(r'<title>([^<]*)</title>', html)

og_title = re.search(r'property=["\']og:title["\'][^>]*content=["\']([^"\'<>]+)', html)
if not og_title:
    og_title = re.search(r'content=["\']([^"\'<>]+)["\'][^>]*property=["\']og:title["\']', html)
res['og_title'] = og_title.group(1) if og_title else None

item_m = re.search(r'"itemName"\s*:\s*"([^"\\]+)"', html)
res['itemName'] = item_m.group(1) if item_m else None

title_m = re.search(r'itemName\s*=\s*"([^"]+)"', html)
res['itemName_var'] = title_m.group(1) if title_m else None

all_images = re.findall(r'https?://(?:si|s)\.geilicdn\.com/[^\s"\'<>]+\.(?:jpg|jpeg|png|webp)', html)
all_images.sort(key=lambda x: ('800' in x or '900' in x), reverse=True)
res['best_img'] = all_images[0] if all_images else None

with open("weidian_results.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2, ensure_ascii=False)
