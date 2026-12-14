from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1300,'height':900})
    pg.goto('file:///home/claude/ec-sumatera/w10/new227.html')
    tab,ids=sys.argv[1],sys.argv[2:]
    pg.locator('#sTab button[data-t="'+tab+'"]').click();pg.wait_for_timeout(400)
    for i in ids:
        print('=====',i);print(pg.locator('#'+i).inner_text())
