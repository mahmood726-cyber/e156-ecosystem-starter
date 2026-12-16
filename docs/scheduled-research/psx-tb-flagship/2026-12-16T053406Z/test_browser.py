from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,re
base=Path(__file__).parent
checks=[]
def check(name,value):
    checks.append({'name':name,'passed':bool(value)})
    if not value: raise AssertionError(name)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content((base/'review.html').read_text())
    check('immediate fixed result','28/202' in page.locator('h2+p').first.inner_text())
    page.keyboard.press('Tab')
    for target in ('source','arithmetic','methods','review'):
        check('keyboard focus '+target,page.evaluate('document.activeElement.getAttribute("href")')=='#'+target)
        check('fragment target '+target,page.locator('#'+target).count()==1)
        page.keyboard.press('Tab')
    check('external links preserve session',page.locator('a[target="_blank"][rel="noopener"]').count()==2)
    scenarios=page.evaluate('''()=>{let a=[];for(let e=0;e<=14;e++)for(let c=0;c<=10;c++){let p=calculate(e,c);a.push([e,c,p.rdPP,p.humanVerified,p.analysisAuthorized,p.busEnvelope])}return a}''')
    check('165 scenarios independently checked',len(scenarios)==165 and all(abs(rd-100*((28+e)*200-(28+c)*202)/(202*200))<1e-12 and not hv and not au and bus is None for e,c,rd,hv,au,bus in scenarios))
    for bad in ('','-1','15','1.5','1e1'):
        page.locator('#e').fill(bad);check('invalid input '+repr(bad),page.locator('#scenario').is_disabled() and 'INVALID' in page.locator('#result').inner_text())
    page.locator('#reset').click();check('restore',page.locator('#e').input_value()=='0' and not page.locator('#scenario').is_disabled())
    page.locator('#e').fill('14');page.locator('#c').fill('10')
    def receipt(button,filename):
        with page.expect_download() as event: page.locator(button).click()
        download=event.value; path=base/filename;download.save_as(path)
        b=path.read_bytes();digest=hashlib.sha256(b).hexdigest();r=page.locator('#receipt').inner_text()
        check(filename+' actual download name',download.suggested_filename==filename)
        check(filename+' independent SHA and length',digest in r and f'{len(b)} bytes' in r and 'application/json;charset=utf-8' in r)
        payload=json.loads(b);check(filename+' export holds',payload['humanVerified'] is False and payload['analysisAuthorized'] is False and payload['busEnvelope'] is None and payload['edition'].endswith('0.1'))
        page.locator('#readback').set_input_files(path);page.wait_for_function("document.getElementById('check').textContent.startsWith('MATCH')")
        check(filename+' browser readback',page.locator('#check').inner_text()=='MATCH — downloaded bytes only.')
        return payload
    s=receipt('#scenario','psx-tb-scenario-0.1.json');check('scenario counts',s['unfavorable']=={'experimental':42,'control':38})
    page.locator('#name').fill('Synthetic reviewer');page.locator('#note').fill('Synthetic observation — not human review. é 😀');page.locator('#decision').select_option('Unsure')
    d=receipt('#draft','psx-tb-draft-0.1.json');check('draft separate from scenario','edited' not in d and d['source']['experimentalLastSeen']==14 and d['decision']=='Unsure')
    path=base/'psx-tb-draft-0.1.json';path.write_bytes(path.read_bytes()+b' ');page.locator('#readback').set_input_files(path);page.wait_for_function("document.getElementById('check').textContent.startsWith('MISMATCH')");check('tampered file rejected',True)
    check('no page errors',not errors)
    result={'environment':'Python Playwright, Chromium '+browser.version+', set_content local HTML (about:blank, no network)','checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),'scenarios':len(scenarios),'rd_min_pp':min(x[2] for x in scenarios),'rd_max_pp':max(x[2] for x in scenarios),'all_reclassified_pp':s['rdPP'],'humanVerified':False,'analysisAuthorized':False}
    browser.close()
(base/'validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
