from playwright.sync_api import sync_playwright
from pathlib import Path
import re
import os
BASE=os.environ.get('PORTFOLIO_URL','http://localhost:3000')
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [320,390,768,1440]:
  page=browser.new_page(viewport={'width':width,'height':1000},reduced_motion='reduce');errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
  for route in ['','experience/','projects/','connect/','resume/']:
   response=page.goto(BASE+'/'+route,wait_until='networkidle');assert response.status==200,(route,response.status)
   assert page.get_by_role('heading',level=1).count()==1,route
   assert page.locator('body').evaluate('(e)=>e.scrollWidth<=innerWidth'),(width,route)
   assert page.locator('link[rel="icon"]').get_attribute('href').startswith('/assets/portrait-icon.png')
   assert page.locator('script[src],link[rel="stylesheet"]').count()==0
   for image in page.locator('.portfolio-view:visible img').all():
    image.scroll_into_view_if_needed();assert image.evaluate('(e)=>e.complete&&e.naturalWidth>0'),image.get_attribute('src')
   if route=='experience/':
    assert page.get_by_text('June 2025 – October 2026',exact=True).is_visible()
    assert page.get_by_text('Supported youth lessons and activities that helped players strengthen tennis fundamentals.',exact=True).is_visible()
    assert 'facility maintenance' in page.locator('#view-experience').inner_text()
    assert page.locator('.education-school img').get_attribute('src')=='/assets/organisations/rsgc-old-transparent.png'
   if route=='connect/':
    assert page.locator('a[href*="linkedin.com"] .contact-symbol').evaluate('(e)=>getComputedStyle(e).color')=='rgb(10, 102, 194)'
    assert page.locator('#view-connect .personal-photo img').is_visible()
    if width==1440:assert page.locator('.contact-options').bounding_box()['x']<page.locator('.connect-intro').bounding_box()['x']
   page.get_by_role('link',name='John Waggott home',exact=True).click();assert page.url==BASE+'/'
  page.get_by_role('link',name='Experience',exact=True).first.click();page.get_by_role('link',name='View résumé',exact=True).click();assert page.url.endswith('/resume/')
  page.get_by_role('link',name='Go back',exact=True).click();page.wait_for_url('**/experience/')
  page.reload();assert page.get_by_role('heading',name='Experience',exact=True).is_visible()
  page.goto(BASE+'/projects.html#boreal-bound');assert page.url.endswith('/projects/#boreal-bound')
  page.goto(BASE+'/#experience');page.wait_for_url('**/experience/')
  assert not errors,errors
  if width in [390,1440]:
   page.goto(BASE+'/');page.screenshot(path=f'/workspace/portfolio-home-final-{width}.png',full_page=True)
   page.goto(BASE+'/connect/');page.screenshot(path=f'/workspace/portfolio-connect-final-{width}.png',full_page=True)
  page.close()
 page=browser.new_page(java_script_enabled=False);page.goto(BASE+'/experience/');assert page.get_by_role('heading',name='Experience',exact=True).is_visible();page.get_by_role('link',name='View résumé',exact=True).click();assert page.locator('.resume-pdf-preview').is_visible()
 browser.close()
source=(Path(os.environ.get('PORTFOLIO_ROOT',Path.cwd()))/'index.html').read_text();assert '<style>' in source and '<script>' in source
print('PASS: one HTML source, all clean and legacy routes, reload, no-JS entry pages, navigation/back, approved images, LinkedIn colour, wording, spaced dates and responsive layouts')
