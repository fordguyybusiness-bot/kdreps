import re, html

raw_html = open('weidian_dump_iphone.html', encoding='utf-8').read()
decoded = html.unescape(raw_html)

m = re.search(r'"itemShareDesc"\s*:\s*"([^"\\]+)"', decoded)
if m:
    print('FOUND DESC:', m.group(1))

m2 = re.search(r'"itemName"\s*:\s*"([^"\\]+)"', decoded)
if m2:
    print('FOUND NAME:', m2.group(1))
