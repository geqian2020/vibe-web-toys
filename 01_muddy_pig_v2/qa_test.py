from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(r'D:\OpenAgents\projects\02_vibemotion_virtual_ip\web_toys\01_muddy_pig_v2')
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True, args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2)
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto((p/'index.html').as_uri(),wait_until='domcontentloaded')
 try:
  page.wait_for_function('window.__PIG_DEMO__',timeout=35000)
  print('READY',page.evaluate('window.__PIG_DEMO__.getState()'))
  (p/'qa_screens').mkdir(exist_ok=True)
  def snap(name): page.screenshot(path=str(p/'qa_screens'/name),type='jpeg',quality=65,scale='css')
  page.wait_for_timeout(1500);snap('01_initial_muddy.jpg')
  page.click('#foam');page.mouse.move(270,470);page.mouse.down();page.mouse.move(330,500,steps=20);page.mouse.up()
  print('FOAM',page.evaluate('window.__PIG_DEMO__.getState()'))
  page.evaluate("__PIG_DEMO__.washProgress(50)");page.wait_for_timeout(500);snap('02_foam_and_wash.jpg')
  page.evaluate('__PIG_DEMO__.washTo99Stubborn()');page.wait_for_timeout(1200);snap('03_99pct_stubborn.jpg');print('99',page.evaluate('window.__PIG_DEMO__.getState()'))
  page.evaluate('__PIG_DEMO__.finishClean(0)');page.wait_for_timeout(700);snap('04_100pct_reward.jpg');print('100',page.evaluate('window.__PIG_DEMO__.getState()'))
  page.click('#skin');print('SKIN',page.evaluate('window.__PIG_DEMO__.getState()'))
 except Exception as e: print('TEST_FAILURE',str(e))
 print('ERRORS',errors)
 b.close()
