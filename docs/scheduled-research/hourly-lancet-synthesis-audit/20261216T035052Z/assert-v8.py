from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); print('Chromium',b.version)
 for width in [390,1280]:
  pg=b.new_page(viewport={'width':width,'height':900},accept_downloads=True); errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content((p/'PSX36-Lancet-01537-0-report-v8.html').read_text()); assert pg.evaluate('document.documentElement.scrollWidth')==width
  assert pg.locator('#primaryReview').is_enabled();pg.locator('#primaryReview').check();pg.locator('#a').fill('3');assert pg.locator('#primaryReview').is_disabled() and not pg.locator('#primaryReview').is_checked();pg.locator('#reset').click();assert pg.locator('#primaryReview').is_enabled() and not pg.locator('#primaryReview').is_checked(); assert pg.locator('#res').inner_text()=='-5.37 pp · RR 0.137'
  pg.locator('#reviewer-v8').fill('TEST ONLY');pg.locator('.review').first.check();pg.locator('.v6review').first.select_option('Disagree');pg.locator('.v7review').first.select_option('Unsure');pg.locator('#primaryReview').check();pg.locator('#export-v8').focus();assert pg.locator('#export-v8').evaluate('(e)=>e===document.activeElement')
  with pg.expect_download() as d:pg.keyboard.press('Enter')
  o=json.loads(Path(d.value.path()).read_text()); assert len(o['rows'])==49 and len(set((r['ledger'],r['id']) for r in o['rows']))==49; assert o['rows'][0]['decision']=='reviewed' and o['rows'][17]['decision']=='Disagree' and o['rows'][32]['decision']=='Unsure';assert o['primary']['source_checked'] and not o['primary']['edited'];assert o['reviewer_alias']=='TEST ONLY';assert o['parent_blob']=='4a1cb6f46f6bed8ac19fabeba58dbbc408227a04'
  pg.locator('#a').fill('3')
  with pg.expect_download() as d:pg.locator('#export-v8').click()
  o=json.loads(Path(d.value.path()).read_text());assert o['primary']['edited'] and not o['primary']['source_checked']
  assert pg.locator('.scroll[tabindex="0"]').count()==pg.locator('.scroll').count(); pg.locator('.scroll').first.focus();assert pg.locator('.scroll').first.evaluate('(e)=>e===document.activeElement')
  pg.emulate_media(media='print'); assert not pg.locator('#review-v8').is_visible();assert not pg.locator('.interactive').is_visible();pg.emulate_media(media='screen');pg.evaluate('scrollTo(0,0)');pg.screenshot(path=str(p/f'v8-{width}.png')); assert not errors;print(f'{width}px: combined export 49 unique ledger rows + primary; keyboard Enter; reset and edit lock; focusable scroll regions; print controls hidden; no page errors: PASS');pg.close()
 b.close()
