import re
html = open('weidian_dump_iphone.html', encoding='utf-8').read()
m = re.search(r'"itemShareDesc"\s*:\s*"([^"\\]+)"', html)
if m:
    print('FOUND:', m.group(1))
else:
    print('NOT FOUND! Lets try non-JSON regex')

m2 = re.search(r'itemShareDesc(?:\"|\')?\s*[:=]\s*(?:\"|\')([^"\'\\]+)(?:\"|\')', html)
if m2:
    print('FOUND WITH M2:', m2.group(1))
else:
    print('NOT FOUND M2')
