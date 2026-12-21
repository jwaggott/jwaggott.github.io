"""Public portfolio navigation, compact experience and résumé regression checks."""
import os, shutil, subprocess
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
BASE=os.environ.get('PORTFOLIO_URL','http://localhost:3000').rstrip('/')
PAGES={'About Me':'index.html','Experience':'experience.html','Projects':'projects.html','Connect':'connect.html'}
with sync_playwright() as p:
 executable=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium')
 launch={'headless':True,'args':['--no-sandbox']}
 if executable:launch['executable_path']=executable
 browser=p.chromium.launch(**launch)
 for width in [320,390,768,1440]:
  page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
  errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
  for label,file in PAGES.items():
   response=page.goto(BASE+'/'+file,wait_until='networkidle');assert response.status==200
   assert page.locator('h1').count()==1
   assert page.locator('body').evaluate('(el)=>el.scrollWidth<=innerWidth'),(label,width)
   assert page.locator('footer,.brand svg').count()==0
   assert page.locator('nav[aria-label="Main navigation"] a').count()==3
   if label=='About Me':
    assert page.locator('.about-intro .eyebrow').count()==0
    assert page.locator('.intro-actions').get_by_role('link',name='Experience',exact=True).is_visible()
    assert page.locator('.intro-actions').get_by_role('link',name='Projects',exact=True).is_visible()
    assert urlsplit(page.url).path=='/' and not urlsplit(page.url).query
   if label=='Experience':
    assert page.get_by_role('tabpanel',name='Work',exact=True).is_visible()
    assert page.locator('[data-job]:visible').count()==1
    assert page.get_by_text('June 2025–October 2026',exact=True).is_visible()
    assert page.get_by_text('Responsibilities',exact=True).count()==0
    page.get_by_role('tab',name='Leadership',exact=True).click()
    assert page.get_by_role('tabpanel',name='Leadership',exact=True).is_visible()
    page.get_by_role('tab',name='Qualifications',exact=True).click()
    assert page.get_by_text('Both expired November 2026',exact=True).is_visible()
    page.get_by_role('tab',name='Awards',exact=True).click()
    assert page.get_by_text('The Stuart Warren Memorial Award',exact=True).is_visible()
    page.get_by_role('tab',name='Work',exact=True).click()
    if width>600:
     page.locator('[data-role-choice="york"]').click()
     assert page.locator('[data-job="york"]').is_visible()
     page.locator('[data-role-choice="front-desk"]').click()
    else:
     page.get_by_label('Choose a role',exact=True).select_option('york')
     assert page.locator('[data-job="york"]').is_visible()
    assert page.get_by_role('link',name='View résumé',exact=True).is_visible()
    if width==1440:
     assert page.locator('body').evaluate('(el)=>el.scrollHeight<=innerHeight+1')
     page.screenshot(path='/tmp/experience-compact-desktop.png',full_page=True)
    if width==390:page.screenshot(path='/tmp/experience-compact-mobile.png',full_page=True)
   if label=='Projects':
    assert page.locator('.project-card').count()==2
    assert page.locator('.project-story').count()==0
    assert page.locator('.page-heading .eyebrow').count()==0
    for img in page.locator('img').all():
     img.scroll_into_view_if_needed();assert img.evaluate('(el)=>el.complete&&el.naturalWidth>0')
    assert page.locator('img[src="assets/boreal-cover.webp"]').count()==1
   if label=='Connect':assert page.get_by_role('link',name='View my résumé').is_visible()
   page.get_by_role('link',name='John Waggott home',exact=True).click()
   assert urlsplit(page.url).path=='/' and not urlsplit(page.url).query
  assert not errors,errors
  page.close()
 page=browser.new_page(java_script_enabled=False,viewport={'width':390,'height':844})
 page.goto(BASE+'/experience.html');assert page.get_by_text('June 2025–October 2026',exact=True).is_visible()
 page.get_by_role('link',name='View résumé',exact=True).click();assert page.locator('.digital-resume').is_visible()
 assert page.get_by_role('link',name='Download PDF',exact=True).is_visible()
 assert page.locator('body').evaluate('(el)=>el.scrollWidth<=innerWidth')
 page.close()
 page=browser.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce')
 page.goto(BASE+'/index.html?v=clean-4');assert urlsplit(page.url).path=='/' and not urlsplit(page.url).query
 page.goto(BASE+'/experience.html');page.get_by_role('tab',name='Work',exact=True).focus()
 page.keyboard.press('ArrowRight');assert page.get_by_role('tab',name='Leadership').get_attribute('aria-selected')=='true'
 page.goto(BASE+'/other.html');page.wait_for_url(lambda url:urlsplit(url).path=='/')
 page.goto(BASE+'/#projects');page.wait_for_url('**/projects.html')
 page.goto(BASE+'/resume.html');assert page.locator('h1').inner_text()=='John Waggott'
 with page.expect_download() as download:page.get_by_role('link',name='Download PDF',exact=True).click()
 assert Path(download.value.path()).read_bytes().startswith(b'%PDF')
 browser.close()
text=subprocess.check_output(['pdftotext','assets/resume/John_Waggott_Resume.pdf','-']).decode()
for value in ['John Waggott','October 2026','85 participants','expired November 2026']:
 assert value in text,value
assert '416-805-1371' not in text
assert 'Boreal Bound' not in text and 'Front Office' not in text
assert '\nProjects\n' not in text
assert 'Pages:           1' in subprocess.check_output(['pdfinfo','assets/resume/John_Waggott_Resume.pdf']).decode()
print('PASS: compact experience, all categories, roles, keyboard, no-JS, clean URLs, project covers, corrected dates and one-page downloadable résumé')
