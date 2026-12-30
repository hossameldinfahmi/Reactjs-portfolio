"""Render cv/cv.html to public/Hossam-Fahmy-CV.pdf. The CV must stay one A4 page."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
here = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / 'public' / 'Hossam-Fahmy-CV.pdf'
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        except Exception: b = await p.chromium.launch(args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 794, 'height': 1123})
        await pg.goto(here.joinpath('cv.html').as_uri()); await pg.evaluate('document.fonts.ready')
        used = await pg.evaluate("(() => { const p = document.querySelector('.page'); const s = getComputedStyle(p); p.style.height = 'auto'; const h = p.scrollHeight; p.style.height = ''; return h; })()")
        print('content height', used, 'of 1123')
        if used > 1123: raise SystemExit('CV no longer fits on one page')
        await pg.pdf(path=str(out), format='A4', print_background=True, prefer_css_page_size=True)
        await b.close(); print('wrote', out)
asyncio.run(main())
