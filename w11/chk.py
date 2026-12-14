import sys,asyncio
from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900})
errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
pg.goto('file:///home/claude/ec-sumatera/w10/new219.html')
tabs=pg.eval_on_selector_all('nav button, .tabs button, [role=tab]','els=>els.map(e=>e.textContent.trim())')
print(tabs)
for i,t in enumerate(tabs):
    pg.evaluate("(i)=>{const e=[...document.querySelectorAll('nav button, .tabs button, [role=tab]')][i];e.click()}",i)
    pg.wait_for_timeout(200)
    txt=pg.evaluate("document.body.innerText")
    vis=pg.evaluate("(()=>{const s=[...document.querySelectorAll('section,.tab,.panel')].filter(e=>e.offsetParent!==null);return s.map(e=>e.innerText).join('\\n')})()")
    import re
    flags=[m for m in re.findall(r'.{30}(?:NaN|undefined|Infinity).{30}',vis)]
    print(i,t,len(vis),flags[:3])
print('errors',errs)
b.close();p.stop()
