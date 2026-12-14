from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900})
pg.goto('file:///home/claude/ec-sumatera/w10/new219.html')
for i,name in ((1,'sum'),(12,'hn'),(10,'oh')):
    pg.evaluate("(i)=>{[...document.querySelectorAll('nav button, .tabs button, [role=tab]')][i].click()}",i);pg.wait_for_timeout(400)
    pg.screenshot(path=f'w10/s_{name}.png',full_page=False)
b.close();p.stop()
