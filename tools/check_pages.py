import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in sys.argv[1:]:
        pg=b.new_page(viewport={'width':390,'height':844})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f); pg.wait_for_timeout(1500)
        print(f.split('/')[-2], 'height', pg.evaluate('document.body.scrollHeight'), 'errors', errs[:3])
        pg.screenshot(path='/tmp/'+f.split('/')[-2]+'.png')
    b.close()
