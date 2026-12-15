from playwright.sync_api import sync_playwright
import pathlib
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':816,'height':1056})
    pg.goto('file://'+str(pathlib.Path('cap.html').resolve())); pg.wait_for_timeout(500)
    print(pg.evaluate("()=>{const f=document.querySelector('footer').getBoundingClientRect();const s=[...document.querySelectorAll('section.s')].pop().getBoundingClientRect();const h=document.querySelector('header').getBoundingClientRect().height;return {hdr:h,sectionBottom:s.bottom,footerTop:f.top,fontsOK:document.fonts.check('12px \"DM Sans\"')&&document.fonts.check('700 12px \"Source Serif 4\"')}}"))
    pg.pdf(path='cap.pdf',width='8.5in',height='11in',print_background=True)
    b.close()
