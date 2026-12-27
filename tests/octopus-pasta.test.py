"""Bilingual source formula and fixed cooking details for octopus pasta."""
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.in_cell=False;self.cells=[];self.tables=0;self.sources=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='table' and 'ing' in a.get('class','').split(): self.tables+=1
        if tag=='td' and 'amt' in a.get('class','').split(): self.in_cell=True;self.cells.append('')
        if tag=='a' and 'notjustfood.blog/' in a.get('href',''): self.sources.append(a['href'])
    def handle_data(self,data):
        if self.in_cell:self.cells[-1]+=data
    def handle_endtag(self,tag):
        if tag=='td':self.in_cell=False
for prefix in ('','en/'):
    s=(ROOT/prefix/'recipes/octopus-pasta-spicy-tomato.html').read_text();page=Page();page.feed(s)
    assert page.tables==3 and len(page.cells)==22,(prefix,len(page.cells))
    assert len(page.sources)==2
    assert any('easy-octopus-pasta-recipe-with-spicy-tomato-sauce' in x for x in page.sources)
    assert any('squid-ink-pasta' in x for x in page.sources)
    for val in (('400','208','20','250','800') if prefix else ('۴۰۰','۲۰۸','۲۰','۲۵۰','۸۰۰')):
        assert any(val in x for x in page.cells),(prefix,val)
    assert page.cells.count('250 ml' if prefix else '۲۵۰ میلی‌لیتر')==2
    assert s.count('class="choice-heading"')==2 and s.count('class="choice-option"')==4
    assert 'data-no-scale' in s and 'data-scale-quantity' in s and 'data-specific-scale' in s
    assert 'octopus-pasta-warm-480.webp' in s and 'octopus-pasta-warm-960.webp' in s
    for time in (('24 hours','1–1½ hours','30 minutes','1–2 minutes') if prefix else ('۲۴ ساعت','۱ تا ۱½ ساعت','۳۰ دقیقه','۱ تا ۲ دقیقه')):assert time in s,(prefix,time)
for f in ('octopus-pasta-warm.webp','octopus-pasta-warm-480.webp','octopus-pasta-warm-960.webp'):assert (ROOT/'images'/f).is_file()
assert 'octopus-pasta-spicy-tomato.html' in (ROOT/'sw.js').read_text()
print('Octopus pasta bilingual ingredients, source and times passed')
