import urllib.request

HEADERS = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Referer": "https://www.google.com/",
}

req = urllib.request.Request('https://weidian.com/item.html?itemID=7242867018', headers=HEADERS)
html = urllib.request.urlopen(req).read().decode('utf-8')

open('weidian_dump_iphone.html', 'w', encoding='utf-8').write(html)
