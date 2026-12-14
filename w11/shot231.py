from playwright.sync_api import sync_playwright
import os
p=sync_playwright().start();b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900})
errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
pg.goto('file://'+os.path.abspath('w11/smoke231/full.html'));pg.wait_for_timeout(600)
names=pg.evaluate("[...document.querySelectorAll('nav button, .tabs button, [role=tab]')].map(b=>b.innerText.trim())")
print(names)
for i,nm in enumerate(names):
    pg.evaluate("(i)=>{[...document.querySelectorAll('nav button, .tabs button, [role=tab]')][i].click()}",i);pg.wait_for_timeout(350)
    pg.screenshot(path=f'w11/smoke231/t{i:02d}.png',full_page=False)
print('errors',errs)
b.close();p.stop()
