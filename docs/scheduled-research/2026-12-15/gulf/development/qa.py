from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in [360,1280]:
  p=b.new_page(viewport={'width':w,'height':860});p.set_default_timeout(2500)
  p.on('pageerror',lambda e:print('ERROR',e))
  p.goto(Path('Vericiguat_Reconstruction_02.html').resolve().as_uri())
  p.screenshot(path=str(w)+'.png')
  print(w,p.evaluate('document.body.scrollWidth'),p.locator('#result').inner_text())
  for i in range(8):
   p.select_option('#choice',index=i);p.select_option('#scenario',index=i)
   for j in range(3):
    p.select_option('#method',index=j)
    assert 'RR 0.' in p.inner_text('#result')
   assert p.evaluate('document.body.scrollWidth')<=w
  p.locator('#fields input').first.fill('0')
  assert 'Check counts' in p.inner_text('#result')
  p.click('#reset')
  p.select_option('#job',index=1);p.select_option('#decision',index=1);p.click('#save')
  assert '1 decisions' in p.inner_text('#count')
  with p.expect_download() as dl:p.click('#export')
  print(dl.value.suggested_filename)
  p.close()
