from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900})
pg.goto('file:///home/claude/ec-sumatera/w10/new225.html')
pg.evaluate("[...document.querySelectorAll('nav button, .tabs button, [role=tab]')][1].click()");pg.wait_for_timeout(500)
pg.locator('#coC1').scroll_into_view_if_needed();pg.wait_for_timeout(300)
pg.locator('#coC1').screenshot(path='w10/s_corr.png')
print(pg.evaluate("document.getElementById('coW').innerText"))
b.close();p.stop()
