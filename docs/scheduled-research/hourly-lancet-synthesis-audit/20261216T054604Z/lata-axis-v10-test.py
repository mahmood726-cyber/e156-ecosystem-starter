from playwright.sync_api import sync_playwright
CSS='''.forest9{font-family:system-ui,sans-serif;max-width:800px}.forest-row{display:grid;grid-template-columns:minmax(200px,1fr) minmax(180px,1fr);gap:12px;align-items:center;border-bottom:1px solid #ddd;padding:9px 0}.forest-label{font-size:1rem;line-height:1.35}.forest-track{position:relative;height:32px;background:#f5f5f5}.forest-track .zero{position:absolute;height:100%;border-left:1px solid #333}@media(max-width:600px){.forest-row{display:block;padding:10px 0}.forest-track{margin-top:6px}}.forest-axis-row{border:0;padding:4px 0}.forest-axis-track{position:relative;height:1.6em;font-size:.8rem}.forest-axis-track span{position:absolute;top:0;white-space:nowrap}.forest-axis-track span:first-child{left:0}.forest-axis-track span:nth-child(2){left:54.5455%;transform:translateX(-50%)}.forest-axis-track span:last-child{right:0}@media(max-width:600px){.forest-axis-row .forest-label{display:none}}'''
HTML='''<!doctype html><html lang="en"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{max-width:1000px;margin:0 auto;padding:24px}@media(max-width:600px){body{padding:14px}}'''+CSS+'''</style><div class="forest9"><div class="forest-row"><div class="forest-label">Primary adjusted KM</div><div class="forest-track"><i class="zero" style="left:54.5455%"></i></div></div><div class="forest-row forest-axis-row" aria-hidden="true"><div class="forest-label"></div><div class="forest-axis-track"><span>−12</span><span>0</span><span>+10</span></div></div></div></html>'''
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    for width in (320,390,600,601,768,1280):
        page=browser.new_page(viewport={'width':width,'height':844})
        page.set_content(HTML)
        track=page.locator('.forest-track').bounding_box();axis=page.locator('.forest-axis-track').bounding_box();zero=page.locator('.zero').bounding_box();label=page.locator('.forest-axis-track span:nth-child(2)').bounding_box()
        assert abs(track['x']-axis['x'])<1 and abs(track['width']-axis['width'])<1,(width,track,axis)
        delta=abs(zero['x']-(label['x']+label['width']/2));assert delta<1,(width,delta)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        print(f'{width}px: track/axis aligned; zero tick offset {delta:.3f}px; no horizontal overflow')
        page.close()
    browser.close()
