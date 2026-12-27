from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.cells = []; self.in_cell = False; self.data_parts = []; self.scaled = []; self.scale_depth = 0
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'td' and 'amt' in d.get('class', '').split(): self.in_cell = True; self.data_parts = []
        if 'data-scale-quantity' in d: self.scale_depth += 1
    def handle_endtag(self, tag):
        if tag == 'td' and self.in_cell: self.cells.append(''.join(self.data_parts).strip()); self.in_cell = False
        if tag == 'span' and self.scale_depth: self.scale_depth -= 1
    def handle_data(self, data):
        if self.in_cell: self.data_parts.append(data)
        if self.scale_depth: self.scaled.append(data)

for prefix in ('', 'en/'):
    path = ROOT / prefix / 'recipes/french-sourdough-baguettes.html'
    source = path.read_text(); page = Page(); page.feed(source)
    assert len(page.cells) == 10
    assert 'joshuaweissman.com/recipes/best-traditional-french-baguettes-recipe' in source
    for n in (('24', '20', '28', '732', '778', '100', '273', '40', '313') if prefix else ('۲۴','۲۰','۲۸','۷۳۲','۷۷۸','۱۰۰','۲۷۳','۴۰','۳۱۳')):
        assert any(n in cell for cell in page.cells), (prefix, n)
    assert 'choice-heading' in source and source.count('class="choice-option"') == 2
    assert 'data-check-key="8"' in source and 'data-check-key="alt:8"' in source
    assert ('340 g each' in source and '385 g' not in source) if prefix else ('۳۴۰ گرم' in source and '۳۸۵ گرم' not in source)
    assert 'callout warn' not in source and 'independently kitchen-tested' not in source and 'آزمایش نشده' not in source
    assert ('data-scale-quantity>6<' in source) if prefix else ('data-scale-quantity>۶<' in source)
    assert 'french-baguette-960.webp' in source
for name in ('french-baguette.webp', 'french-baguette-480.webp', 'french-baguette-960.webp'):
    assert (ROOT / 'images' / name).is_file()
print('French sourdough baguette bilingual formula and source checks passed')
