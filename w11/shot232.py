import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1200,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/ec-sumatera/w11/new232.html')
        await pg.get_by_text('Produktivitas Pemanen',exact=False).first.click()
        el=pg.locator('#pnKl');await el.scroll_into_view_if_needed();await el.screenshot(path='/home/claude/ec-sumatera/w11/smoke232/kl.png')
        await pg.set_viewport_size({'width':400,'height':800});await el.screenshot(path='/home/claude/ec-sumatera/w11/smoke232/kl_m.png')
        print('errors',errs, await pg.evaluate('document.documentElement.scrollWidth'));await b.close()
asyncio.run(main())
