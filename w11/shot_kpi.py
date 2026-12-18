import sys, json
from playwright.sync_api import sync_playwright
src='file:///home/claude/ec-sumatera/w11/new238.html'; out='/home/claude/ec-sumatera/w11/smoke238'
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    for w,h,tag in [(1280,900,'d'),(400,860,'m')]:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto(src); pg.wait_for_timeout(600)
        pg.click('#sTab button[data-t="KP"]'); pg.wait_for_timeout(300)
        for k in ['REG','2121','2124','2131','MILL','DANO']:
            pg.click(f'#kpSc button[data-k="{k}"]'); pg.wait_for_timeout(150)
            sw=pg.evaluate('document.documentElement.scrollWidth')
            print(tag,k,'scrollWidth',sw, 'rows',pg.evaluate('document.querySelectorAll("#kpTb tbody tr").length'))
            if tag=='d' or k=='REG': pg.locator('#tabKP').screenshot(path=f'{out}/kp_{tag}_{k}.png')
    print('errors',errs); b.close()
