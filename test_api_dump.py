import sys
import json
sys.path.insert(0, './api')
import scrape

res = scrape.scrape_weidian('7242867018')

with open('test_res.json', 'w', encoding='utf-8') as f:
    json.dump(res, f, ensure_ascii=False)
