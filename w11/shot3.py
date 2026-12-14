from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900},device_scale_factor=1)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/ec-sumatera/w10/new227.html')
    tid=pg.evaluate('document.getElementById("rcSec").closest("[id^=tab]").id')[3:];pg.locator('#sTab button[data-t="'+tid+'"]').click()
    pg.wait_for_timeout(500)
    el=pg.locator('#rcSec');el.scroll_into_view_if_needed();el.screenshot(path='w10/s_rc.png')
    print(errs, pg.locator('#rcSec').inner_text()[:600])
