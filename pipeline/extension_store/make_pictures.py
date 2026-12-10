"""Makes the Chrome Web Store pictures. Run: python make_pictures.py BUILT_EXTENSION_FOLDER OUTPUT_FOLDER"""
import sys, tempfile
import asyncio, base64
from playwright.async_api import async_playwright
EXT, OUT = sys.argv[1], sys.argv[2]
SHOTS=[("rug","Find the right rug size","Living room, dining table or bed"),
       ("curtain","Curtain width and length","Panels and drop, worked out for you"),
       ("paint","How much paint to buy","Doors, windows, coats and spare included"),
       ("wallpaper","How many wallpaper rolls","Pattern repeat counted")]
def b64(b): return "data:image/png;base64,"+base64.b64encode(b).decode()
BASE="<style>*{margin:0;box-sizing:border-box}body{background:radial-gradient(110% 120% at 20% 0,#1c2133,#06080d);color:#ede8dc;font-family:Archivo,Arial,sans-serif;overflow:hidden}h1{font-family:'Cormorant Garamond',Georgia,serif;color:#f3dd8f}</style>"
async def main():
    async with async_playwright() as p:
        ctx=await p.chromium.launch_persistent_context(tempfile.mkdtemp(),channel="chromium",headless=True,
            args=[f"--disable-extensions-except={EXT}",f"--load-extension={EXT}"])
        m=await ctx.new_page(); await m.goto("chrome://extensions"); await m.wait_for_timeout(800)
        eid=await m.evaluate("document.querySelector('extensions-manager').shadowRoot.querySelector('extensions-item-list').shadowRoot.querySelector('extensions-item').id")
        pop=await ctx.new_page(); await pop.set_viewport_size({"width":452,"height":600}); await pop.goto(f"chrome-extension://{eid}/popup.html")
        b=await p.chromium.launch(); pg=await b.new_page()
        for n,(tab,head,sub) in enumerate(SHOTS,1):
            await pop.click(f"[data-t={tab}]"); await pop.wait_for_timeout(700)
            png=await pop.screenshot(full_page=True)
            await pg.set_viewport_size({"width":1280,"height":800})
            await pg.set_content(BASE+f"""<body style="width:1280px;height:800px;display:flex;align-items:center;gap:70px;padding:0 90px">
<div style="flex:1"><p style="letter-spacing:5px;color:#d4af37;font-size:18px">ELEGANT LIFE ROOM CALCULATOR</p><h1 style="font-size:68px;line-height:1.08;margin:22px 0">{head}</h1><p style="font-size:28px;color:#c3c9d4">{sub}</p><p style="margin-top:38px;font-size:21px;color:#a3aab6">Metric or feet · Works offline</p></div>
<div style="height:730px;width:452px;border-radius:18px;overflow:hidden;border:1px solid #3a4054;box-shadow:0 40px 90px -30px #d4af3766;background:#07090f"><img src="{b64(png)}" style="width:450px;display:block"></div></body>""")
            await pg.screenshot(path=f"{OUT}/screenshot-{n}.png")
        icon=open(EXT+"/icons/128.png","rb").read()
        await pg.set_viewport_size({"width":440,"height":280})
        await pg.set_content(BASE+f"""<body style="width:440px;height:280px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<img src="{b64(icon)}" width="76" height="76"><h1 style="font-size:36px;margin:14px 0 6px">Room Calculator</h1><p style="font-size:16px;color:#c3c9d4">Rug · Curtain · Paint · Wallpaper</p></body>""")
        await pg.screenshot(path=f"{OUT}/promo-small-440x280.png")
        await b.close(); await ctx.close()
asyncio.run(main())
