"""The whole site uses locally hosted fonts, including offline and mixed-script text."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
css = (ROOT / 'assets/theme.css').read_text()
sw = (ROOT / 'sw.js').read_text()
fonts = list((ROOT / 'assets/fonts').glob('*.woff2'))
assert len(fonts) == 15
assert '--sans:"Barlow","Vazirmatn"' in css and '--latin:var(--sans)' in css
assert 'font-weight:100 900' in css
for font in fonts:
    assert font.read_bytes()[:4] == b'wOF2', font
    assert f'fonts/{font.name}' in css and f'./assets/fonts/{font.name}' in sw, font
for weight in (300, 400, 500, 600, 700, 800, 900):
    for style in ('normal', 'italic'):
        assert re.search(r'@font-face\{font-family:"Barlow";[^}]*font-style:' + style + r';font-weight:' + str(weight) + r';', css)
assert (ROOT / 'assets/fonts/OFL-Barlow.txt').is_file()
assert (ROOT / 'assets/fonts/OFL-Vazirmatn.txt').is_file()
for page in ROOT.rglob('*.html'):
    if '.git' in page.parts: continue
    text = page.read_text()
    assert 'fonts.googleapis.com' not in text and 'fonts.gstatic.com' not in text, page
    assert 'assets/theme.css?v=2.8.47' in text, page
print('Self-hosted Barlow and Vazirmatn fonts, offline cache and site pages passed')

assert '"./assets/theme.css?v=2.8.47"' in sw
assert 'pathname.endsWith("/assets/theme.css") ? {} : { ignoreSearch: true }' in sw
assert 'table,button,input,select,textarea,optgroup,option,kbd,code,samp,pre{font-family:inherit}' in css
