"""Functional checks for the employer-facing portfolio; run against port 3000."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('PORTFOLIO_URL','http://localhost:3000')
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    for width in [320,390,768,1440]:
        page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
        errors=[]
        page.on('pageerror',lambda error:errors.append(str(error)))
        response=page.goto(BASE,wait_until='networkidle')
        assert response.status==200
        assert page.locator('h1').count()==1
        assert page.locator('dialog').count()==0
        assert page.locator('body').evaluate('(el)=>el.scrollWidth<=innerWidth'),width
        for section in ['projects','experience','about','contact']:
            page.get_by_role('navigation',name='Main navigation').get_by_role('link',name=section.capitalize(),exact=True).click()
            assert page.url.endswith('#'+section)
            assert page.evaluate('document.activeElement.id')==section
            assert page.locator('#'+section).evaluate('(el)=>el.getAnimations().length')==0
            assert page.locator('body').evaluate('(el)=>el.scrollWidth<=innerWidth')
        page.get_by_text('More leadership & qualifications',exact=True).click()
        assert page.get_by_role('heading',name='DELF B2').is_visible()
        for image in page.locator('img').all():
            image.scroll_into_view_if_needed()
            assert image.get_attribute('alt')
            assert image.evaluate('(el)=>el.complete&&el.naturalWidth>0')
        assert page.locator('a[href="https://github.com/jwaggott/borealbound"]').count()==1
        assert page.locator('a[href="https://github.com/jwaggott/front-office"]').count()==1
        assert page.locator('a[href^="mailto:"]').count()==2
        assert not errors,errors
        if width in [390,1440]:
            page.goto(BASE,wait_until='networkidle')
            page.screenshot(path=f'/tmp/portfolio-after-{width}.png',full_page=True)
        page.close()
    page=browser.new_page(java_script_enabled=False,viewport={'width':390,'height':844})
    page.goto(BASE+'/#projects')
    assert page.get_by_role('heading',name='Boreal Bound',exact=True).is_visible()
    assert page.get_by_role('link',name='Try Boreal Bound').get_attribute('href')=='https://jwaggott.github.io/borealbound/'
    page.get_by_role('navigation').get_by_role('link',name='Contact',exact=True).click()
    assert page.url.endswith('#contact')
    page.get_by_role('link',name='Back to top').click()
    page.close()
    page=browser.new_page(viewport={'width':1280,'height':900},reduced_motion='no-preference')
    page.goto(BASE)
    page.keyboard.press('Tab')
    assert page.evaluate('document.activeElement.textContent')=='Skip to content'
    page.keyboard.press('Enter')
    assert page.evaluate('document.activeElement.id')=='main'
    page.get_by_role('navigation').get_by_role('link',name='Projects',exact=True).click()
    assert page.locator('#projects').evaluate('(el)=>el.getAnimations().some(a=>a.effect.getTiming().duration===180)')
    page.go_back()
    assert not page.url.endswith('#projects')
    page.close()
    browser.close()
print('PASS: four viewports, direct links, keyboard focus, images, no-JS access, history, motion and reduced motion')
