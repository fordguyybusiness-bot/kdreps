import re
import json

html = open('weidian_dump.html', encoding='utf-8').read()
m = re.search(r'"itemShareDesc"\s*:\s*"([^"\\]+)"', html)
if m:
    print('FOUND IN GENERIC DUMP:', m.group(1))
else:
    print('NOT FOUND IN GENERIC DUMP')
