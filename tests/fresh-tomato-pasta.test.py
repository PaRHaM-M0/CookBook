from pathlib import Path
root = Path(__file__).resolve().parents[1]
for prefix in ('', 'en/'):
    html = (root / prefix / 'recipes/pasta-with-fresh-tomatoes.html').read_text()
    assert html.count('<li><h4>') == 8
    assert '<ol class="steps" start="4">' in html
    assert 'data-specific-scale' in html
    assert html.count('data-scale-quantity') >= 3
    assert '30–60' in html or '۳۰–۶۰' in html
    assert '6–8' in html or '۶–۸' in html
    assert 'theclevercarrot.com' in html and 'lacucinaitaliana.com' in html
    assert ('آزمایش نشده' in html if not prefix else 'not been personally kitchen-tested' in html)
    assert ('پونهٔ کوهی' in html if not prefix else 'oregano' in html)
    assert ('./'+prefix+'recipes/pasta-with-fresh-tomatoes.html') in (root/'sw.js').read_text()
print('Fresh tomato pasta bilingual structure and sources passed')
