from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
import hashlib,json
P=Path(__file__).parent
with sync_playwright() as p, TemporaryDirectory() as td:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for f in [P/'workspace.html',*sorted(P.glob('supplement_review_v*.html'))]:
  page=b.new_page(accept_downloads=True,viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(f.read_text());page.locator('#name' if f.name=='workspace.html' else '#reviewer').fill('Synthetic Réview 30');page.locator('#start').click();page.locator('input[value=agree]').first.check()
  with page.expect_download() as d: page.locator('#export').click()
  dest=Path(td)/d.value.suggested_filename;d.value.save_as(dest);raw=dest.read_bytes();sha=hashlib.sha256(raw).hexdigest();r=page.locator('#psx-export-receipt');r.wait_for();assert r.get_attribute('aria-live')=='polite';assert sha in r.inner_text() and str(len(raw))+' UTF-8 bytes' in r.inner_text() and d.value.suggested_filename in r.inner_text();assert 'not scientific validation' in r.inner_text();assert json.loads(raw)['reviewer']=='Synthetic Réview 30';assert not errors,errors;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');print(f.name,len(raw),sha,'PASS');page.close()
 b.close()
