"""Optional frontend smoke test: pip install playwright; install Chromium; serve static files on port 8765."""
import os
from playwright.sync_api import sync_playwright
BASE=os.environ.get('PORTFOLIO_TEST_URL','http://127.0.0.1:8765')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1000})
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.route('https://raw.githubusercontent.com/**',lambda route: route.abort())
    page.route('https://api.github.com/users/**',lambda route: route.fulfill(json={'public_repos':42,'followers':7}))
    page.goto(BASE)
    page.locator('.feature').first.wait_for()
    assert page.locator('.feature').count()==3
    assert page.locator('#count').inner_text()=='19'
    assert page.locator('.project').count()==6
    page.locator('#more').click(); assert page.locator('.project').count()==19
    page.locator('#search').fill('wafer'); assert page.locator('.project').count()==1
    page.locator('#search').fill('nothingmatches123'); assert 'No projects' in page.locator('#project-grid').inner_text()
    page.locator('#search').fill(''); page.get_by_role('button',name='AI / ML',exact=True).click(); assert page.locator('.project').count()==4
    page.get_by_role('button',name='All',exact=True).click();page.locator('#sort').select_option('az'); assert page.locator('.project h3').first.inner_text()=='5G Carrier Aggregation'
    page.locator('#theme').click(); assert page.locator('html').get_attribute('data-theme')=='dark';page.reload(); assert page.locator('html').get_attribute('data-theme')=='dark';page.locator('#theme').click()
    page.locator('#github-refresh').click(); page.wait_for_function("document.querySelector('#github-info').textContent.includes('42 public')")
    page.locator('#name').fill('Test Name');page.locator('#email').fill('test@example.com');page.locator('#message').fill('Hello');assert page.locator('#contact-form').evaluate('(f)=>f.checkValidity()')
    page.screenshot(path='/tmp/portfolio-desktop.png',full_page=False)
    page.goto(BASE+'/project.html?id=fall-detection');page.get_by_role('heading',name='AI Fall Detection V2').wait_for(); assert 'My role' in page.locator('#case').inner_text()
    page.goto(BASE+'/project.html?id=unknown');page.get_by_role('heading',name='Project not found.').wait_for()
    page.goto(BASE+'/resume.html');assert page.get_by_role('button',name='Print / Save as PDF').is_visible()
    page.set_viewport_size({'width':390,'height':844});page.goto(BASE);page.locator('.feature').first.wait_for();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.locator('#menu').click();assert page.locator('#nav').is_visible();page.get_by_role('link',name='Work',exact=True).click();assert not page.locator('#nav').is_visible();page.evaluate('scrollTo(0,0)');page.wait_for_timeout(400);page.screenshot(path='/tmp/portfolio-mobile.png')
    assert not errors,errors
    browser.close()
    print('PASS: 19 projects, featured cards, show all, search/empty state, category filter, sort, theme persistence, mocked GitHub stats, contact validation, project routes, resume, mobile menu and overflow, no JavaScript runtime errors.')
