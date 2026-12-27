"""Keep the bilingual sauce, selector, counts and burger links in sync."""
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'fast-food-sauce-copycat-collection.html'
class SaucePage(HTMLParser):
    def __init__(self):
        super().__init__(); self.tabs=[]; self.sections=[]; self.table=False; self.cell=False; self.values=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); classes=a.get('class','').split()
        if tag=='button' and a.get('data-set-sauce'): self.tabs.append(a['data-set-sauce'])
        if tag=='section' and 'only-sauce' in classes: self.sections.append(a.get('id'))
        if tag=='table' and 's-patty-melt' in classes: self.table=True
        if self.table and tag=='td' and 'amt' in classes: self.cell=True; self.values.append('')
    def handle_data(self, data):
        if self.cell: self.values[-1]+=data
    def handle_endtag(self, tag):
        if tag=='td': self.cell=False
        if tag=='table': self.table=False

for prefix in ('','en/'):
    page=(ROOT/prefix/'recipes'/SLUG).read_text(); parser=SaucePage();parser.feed(page)
    assert len(parser.sections)==11 and len(set(parser.sections))==11
    assert parser.tabs[0]=='all' and set(parser.tabs[1:])==set(parser.sections)
    assert parser.sections[-1]=='patty-melt' and len(parser.values)==9
    assert 'body[data-sauce="patty-melt"] .only-sauce:not(.s-patty-melt)' in page
    assert "'garlic-aioli','patty-melt'" in page
    assert 'best-patty-melt-burger-recipe' in page
    assert all(n in ''.join(parser.values) for n in (('28','180','130','15','27') if prefix else ('۲۸','۱۸۰','۱۳۰','۱۵','۲۷')))
    labels=re.findall(r'<span class="phase-no">(Sauce \d+ of \d+|سس [۰-۹]+ از [۰-۹]+)</span>',page)
    assert len(labels)==11
    assert all(x.endswith('of 11' if prefix else 'از ۱۱') for x in labels)
    for name,count in [('30-minute-pub-burger',1),('grand-unified-burger',2),('low-calorie-high-protein-double-smash-cheeseburger',1)]:
        burger=(ROOT/prefix/'recipes'/f'{name}.html').read_text()
        assert burger.count(f'{SLUG}?sauce=patty-melt#patty-melt')==count, (prefix,name)
    low=(ROOT/prefix/'recipes/low-calorie-high-protein-double-smash-cheeseburger.html').read_text()
    assert ('changes the burger’s calorie' if prefix else 'کالری و پروتئین برگر را تغییر می‌دهد') in low
assert '11 Sauces' in (ROOT/'assets/recipes.js').read_text()
print('Patty melt sauce, selector counts and bilingual burger links passed')
