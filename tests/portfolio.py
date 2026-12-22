"""Public portfolio navigation, editorial experience and résumé regression checks."""
import os, shutil, subprocess, re, json, hashlib
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
BASE=os.environ.get('PORTFOLIO_URL','http://localhost:3000').rstrip('/')
PAGES={'About Me':'index.html','Experience':'experience/','Projects':'projects/','Connect':'connect/'}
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
   if label!='About Me':assert urlsplit(page.url).path=='/'+file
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
    assert page.locator('.employer-group').count()==2
    assert page.locator('.employment-role').count()==3
    for img in page.locator('.employer-logo,.experience-vignette').all():
     assert img.evaluate('(el)=>el.complete&&el.naturalWidth>0')
    if width==1440:
     assert page.locator('.experience-sidebar').bounding_box()['x']>page.locator('.experience-primary').bounding_box()['x']
    if width==390:
     assert page.locator('.experience-sidebar').bounding_box()['y']>page.locator('.experience-primary').bounding_box()['y']
    assert page.locator('.leadership-record-grid article').count()==6
    assert page.locator('.award-record article').count()==2
    assert page.get_by_text('June 2025–October 2026',exact=True).is_visible()
    assert page.get_by_text('Responsibilities',exact=True).count()==0
    assert page.locator('[role="tab"],[role="tabpanel"]').count()==0
    for target in ['work','leadership','qualifications','awards']:
     assert page.locator('#'+target).is_visible()
    assert page.get_by_role('link',name='View résumé',exact=True).is_visible()
    if width in [390,1440]:page.screenshot(path=f'/tmp/experience-record-{width}.png',full_page=True)
   if label=='Projects':
    assert page.locator('.project-card').count()==2
    assert page.locator('.project-story').count()==0
    assert page.locator('.page-heading .eyebrow').count()==0
    for img in page.locator('img').all():
     img.scroll_into_view_if_needed();assert img.evaluate('(el)=>el.complete&&el.naturalWidth>0')
    assert page.locator('img[src="/assets/boreal-cover.webp"]').count()==1
   if label=='Connect':
    assert page.get_by_role('link',name='Résumé Download PDF',exact=True).get_attribute('download') is not None
    assert page.locator('a[href="resume.html"]').count()==0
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
 page=browser.new_page(viewport={'width':390,'height':844})
 for source,label in [('experience/','View résumé')]:
  page.goto(BASE+'/'+source)
  page.get_by_role('link',name=label).click()
  assert page.locator('.resume-pdf-preview img').evaluate('(e)=>e.complete&&e.naturalWidth>0')
  assert page.locator('body').evaluate('(e)=>e.scrollWidth<=innerWidth')
  page.get_by_role('link',name='Go back',exact=True).click()
  page.wait_for_url('**/'+source)
 page.goto(BASE+'/resume.html')
 assert page.get_by_role('link',name='Go back',exact=True).get_attribute('href')=='/'
 page.close()
 page=browser.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce')
 page.goto(BASE+'/index.html?v=clean-4');assert urlsplit(page.url).path=='/' and not urlsplit(page.url).query
 page.goto(BASE+'/other.html');page.wait_for_url(lambda url:urlsplit(url).path=='/')
 page.goto(BASE+'/#projects');page.wait_for_url('**/projects/')
 page.goto(BASE+'/resume.html');assert page.locator('h1').inner_text()=='John Waggott'
 with page.expect_download() as download:page.get_by_role('link',name='Download PDF',exact=True).click()
 assert Path(download.value.path()).read_bytes().startswith(b'%PDF')
 browser.close()
text=subprocess.check_output(['pdftotext','assets/resume/John_Waggott_Resume.pdf','-']).decode()
for value in ['John Waggott','October 2026','85 participants','expired November 2026']:
 assert value in text,value
assert not re.search(r'\b\d{3}[- .]\d{3}[- .]\d{4}\b', text)
assert 'Boreal Bound' not in text and 'Front Office' not in text
assert '\nProjects\n' not in text
assert 'Pages:           1' in subprocess.check_output(['pdfinfo','assets/resume/John_Waggott_Resume.pdf']).decode()
print('PASS: editorial experience, grouped employers, responsive columns, logos, no-JS, clean URLs and résumé')

manifest=json.loads(Path('resume/build.json').read_text())
assert hashlib.sha256(Path('assets/resume/John_Waggott_Resume.pdf').read_bytes()).hexdigest()==manifest['pdf_sha256']
assert hashlib.sha256(Path('assets/resume/John_Waggott_Resume_Preview.webp').read_bytes()).hexdigest()==manifest['preview_sha256']
assert manifest['pdf_sha256'] in Path('resume.html').read_text()
