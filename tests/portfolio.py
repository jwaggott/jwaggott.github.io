"""Check the four-page illustrated portfolio against port 3000."""
import os
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
BASE=os.environ.get('PORTFOLIO_URL','http://localhost:3000').rstrip('/')
PAGES={'About Me':'index.html','Experience':'experience.html','Projects':'projects.html','Connect':'connect.html'}
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [320,390,768,1440]:
  page=browser.new_page(viewport={'width':width,'height':1000},reduced_motion='reduce')
  errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
  for label,file in PAGES.items():
   r=page.goto(BASE+'/'+file,wait_until='networkidle');assert r.status==200,file
   assert page.locator('h1').count()==1
   assert page.locator('dialog,footer').count()==0
   assert page.get_by_role('navigation').get_by_role('link',name='Other',exact=True).count()==0
   assert page.locator('body').evaluate('(el)=>el.scrollWidth<=innerWidth'),(width,file)
   active=page.get_by_role('navigation').locator('[aria-current="page"]')
   assert active.count()==(0 if label=='About Me' else 1)
   if label!='About Me':assert active.inner_text()==label
   assert page.locator('.brand svg').count()==0
   assert page.get_by_role('navigation').get_by_role('link',name='About Me',exact=True).count()==0
   assert page.locator('main').evaluate('(el)=>el.getAnimations().length')==0
   if label=='About Me':
    assert page.get_by_role('heading',name='Hi, I’m John.').is_visible()
    assert page.locator('.project-card,.role').count()==0
    assert page.locator('.about-intro > .eyebrow').count()==0
    assert page.locator('.hero-art img').evaluate('(el)=>el.complete&&el.naturalWidth>0')
    if width in [390,1440]:page.screenshot(path=f'/tmp/illustrated-home-{width}.png',full_page=True)
   if label=='Projects':
    assert page.locator('.project-card').count()==2
    assert page.locator('.page-heading .eyebrow').count()==0
    assert page.get_by_role('link',name='Try Boreal Bound').is_visible()
    assert page.locator('.project-story').count()==0
    for image in page.locator('img').all():
     image.scroll_into_view_if_needed();assert image.evaluate('(el)=>el.complete&&el.naturalWidth>0')
   if label=='Experience':
    assert page.get_by_role('heading',name='DELF B2').is_visible()
    assert page.locator('.work-entry').count()==3
    assert page.locator('.page-heading .eyebrow').count()==0
    assert page.locator('.leadership-list article').count()==6
    assert page.locator('.responsibilities[open]').count()==0
    page.get_by_text('Responsibilities',exact=True).first.click()
    assert page.locator('.responsibilities').first.locator('p').is_visible()
   if label=='Connect':assert page.locator('a[href="mailto:johnwaggott7@gmail.com"]').count()==1
   page.get_by_role('link',name='John Waggott home',exact=True).click()
   assert urlsplit(page.url).path.endswith('/index.html')
  page.goto(BASE+'/index.html')
  page.get_by_role('navigation').get_by_role('link',name='Projects',exact=True).click()
  assert urlsplit(page.url).path.endswith('/projects.html')
  page.go_back();assert urlsplit(page.url).path.endswith('/index.html')
  assert not errors,errors
  page.close()
 for label,file in PAGES.items():
  page=browser.new_page(java_script_enabled=False,viewport={'width':390,'height':844})
  page.goto(BASE+'/'+file);assert page.locator('h1').is_visible()
  page.get_by_role('navigation').get_by_role('link',name='Connect',exact=True).click()
  assert urlsplit(page.url).path.endswith('/connect.html');page.close()
 page=browser.new_page(viewport={'width':1440,'height':1000},reduced_motion='no-preference')
 page.goto(BASE+'/index.html',wait_until='domcontentloaded')
 page.keyboard.press('Tab');assert page.evaluate('document.activeElement.textContent')=='Skip to content'
 page.keyboard.press('Enter');assert page.evaluate('document.activeElement.id')=='main'
 page.goto(BASE+'/other.html');page.wait_for_url('**/index.html*')
 page.goto(BASE+'/#projects');page.wait_for_url('**/projects.html')
 page.goto(BASE+'/#front-office');page.wait_for_url('**/projects.html#front-office')
 page.close();browser.close()
print('PASS: four separate pages, four viewports, navigation and Back, image loading, disclosures, keyboard, no-JS, reduced motion and old links')
