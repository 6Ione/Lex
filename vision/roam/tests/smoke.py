from pathlib import Path
from playwright.sync_api import sync_playwright
import os, re, base64, json
root=Path(__file__).resolve().parents[1]; out=Path(os.environ.get('LEX_PREVIEW_DIR','/tmp/lex-roam-preview'));out.mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1540,'height':700});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 html=(root/'index.html').read_text();html=re.sub(r'<link rel="stylesheet"[^>]*>',lambda m:'<style>'+ (root/'css/roam.css').read_text()+'</style>',html)
 files={f.stem:'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in (root/'assets').glob('*.png')}
 storage={}
 def load():
  h=re.sub(r'<script src="js/([^?]+)\?v=030"></script>',lambda m:'<script>'+ (root/'js'/m[1]).read_text().replace("'assets/'+name+'.png?v=030'",'window.__assets[name]')+'</script>',html)
  h=h.replace('<body>','<body><script>window.__assets='+json.dumps(files)+';window.__saved='+json.dumps(storage)+';Object.defineProperty(window,"localStorage",{value:{getItem:function(k){return window.__saved[k]||null},setItem:function(k,v){window.__saved[k]=v;}}});</script>')
  page.set_content(h,wait_until='load')
 load();page.wait_for_function('window.LexRoamStatus && LexRoamStatus().ready');get=lambda:page.evaluate('LexRoamStatus()');assert not get()['missingAssets'],get();page.click('#enter');page.wait_for_timeout(350);page.screenshot(path=str(out/'apartment.png'))
 first=get();page.keyboard.press('ArrowUp');page.wait_for_timeout(200);a=get();assert a['y']<first['y']-.05,(first,a)
 page.keyboard.press('ArrowRight');page.wait_for_timeout(200);assert get()['angle']>a['angle']+.05
 page.click('#mapBtn');page.get_by_role('button',name='02  /  Rainline District',exact=False).click();page.wait_for_timeout(300);assert get()['location']=='street';page.screenshot(path=str(out/'street.png'))
 # Unit checks for every spawn, collision boundaries and doorway visibility.
 assert page.evaluate("""(()=>{var e=new LexEngine(document.createElement('canvas'));for(var id of LexWorldOrder){var w=LexWorld[id];e.enter(w);if(!e.clear(e.p.x,e.p.y)||e.clear(.2,.2))return false;for(var o of w.objects){if(o.kind!=='travel')continue;var x=o.x<2?o.x+.75:o.x-.75;e.p={x:x,y:o.y,a:o.x<2?Math.PI:0};if(!e.near()||e.near().id!==o.id)return false;}}e.enter(LexWorld.apartment,[5,1.4,-Math.PI/2]);for(var j=0;j<30;j++)e.move(1,0,0,.05);return e.p.y>=1.19;})()""")
 page.click('#mapBtn');page.get_by_role('button',name='03  /  Afterlight Café',exact=False).click();page.wait_for_timeout(350);assert get()['location']=='cafe';page.screenshot(path=str(out/'cafe.png'))
 # Turn toward the physical cafe exit with arrow events, then use it.
 page.keyboard.down('ArrowRight')
 for i in range(40):
  if get()['angle']>2.85:break
  page.keyboard.down('ArrowRight');page.wait_for_timeout(85)
 page.keyboard.up('ArrowRight');page.wait_for_timeout(200)
 assert get()['near']=='exit',get();page.click('#interact');assert get()['location']=='street',get()
 # Menu select cafe again for preference restore check.
 page.click('#mapBtn');page.get_by_role('button',name='03  /  Afterlight Café',exact=False).click()
 page.click('#settingsBtn');page.get_by_role('button',name='Cursor steering: Off').click();page.click('#close');old=get()['angle'];page.mouse.move(1230,350);page.wait_for_timeout(240);assert get()['angle']>old+.03,(old,get());page.mouse.move(770,350);page.wait_for_timeout(180);page.click('#settingsBtn');page.get_by_role('button',name='Cursor steering: On').click();page.select_option('#quality','low');assert get()['quality']==320;page.click('#close');page.click('#ambient');assert get()['rest'];page.click('#resume');assert not get()['rest'];storage.update(page.evaluate('window.__saved'));page.goto('about:blank');load();page.wait_for_function('window.LexRoamStatus && LexRoamStatus().ready');assert get()['location']=='cafe' and get()['quality']==320;assert not errors,errors
 print('PASS: embedded assets and simulated storage; assets, three scenes, arrow movement, collision, doorway visibility, physical door travel, menu travel, cursor steering, quality, rest/resume, local storage reload. No JS errors.')
 b.close()
