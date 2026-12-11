import os, sys, asyncio
from playwright.async_api import async_playwright
vid = sys.argv[1]; out = sys.argv[2]; times = [float(x) for x in sys.argv[3].split(",")]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1920,"height":1080})
        await pg.goto("file://" + os.path.abspath(f"comp_{vid}/index.html"), wait_until="domcontentloaded"); await pg.wait_for_timeout(500)
        for i, t in enumerate(times):
            await pg.evaluate(f'window.__timelines["{vid}"].seek({t}); 0'); await pg.wait_for_timeout(60)
            await pg.screenshot(path=f"{out}_{i:02d}.png")
        await b.close()
asyncio.run(main())
