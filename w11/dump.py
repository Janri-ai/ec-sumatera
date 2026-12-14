from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1300,'height':900})
    pg.goto('file:///home/claude/ec-sumatera/w10/new227.html')
    for t in sys.argv[1:]:
        pg.locator('#sTab button[data-t="'+t+'"]').click();pg.wait_for_timeout(500)
        print('=====',t);print(pg.locator('#tab'+t).inner_text()[:int(6000)])
