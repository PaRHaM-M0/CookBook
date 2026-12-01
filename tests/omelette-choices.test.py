#!/usr/bin/env python3
"""Check bilingual ingredient branches without browser or third-party dependencies."""
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = self.in_row = False
        self.rows = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'table' and 'ing' in a.get('class', '').split(): self.in_table = True
        if tag == 'tr' and self.in_table:
            self.in_row = True
            self.rows.append({'attrs': a, 'text': ''})
    def handle_data(self, data):
        if self.in_row: self.rows[-1]['text'] += data
    def handle_endtag(self, tag):
        if tag == 'tr': self.in_row = False
        if tag == 'table': self.in_table = False

def visible(row, variant, base, fat):
    a = row['attrs']
    return all(not a.get(k) or val in a[k].split() for k, val in
               [('data-variants', variant), ('data-bases', base), ('data-fats', fat)])

pages = []
for folder in ['recipes', 'en/recipes']:
    p = Parser(); p.feed((ROOT / folder / 'iranian-coffeehouse-omelette.html').read_text())
    pages.append(p.rows)
assert [r['attrs'] for r in pages[0]] == [r['attrs'] for r in pages[1]], 'Bilingual branches differ'
for rows, words in zip(pages, [
    {'egg':'تخم‌مرغ', 'mother':'مایهٔ مادر', 'onion':'پیاز زرد', 'sausage':'سوسیس گوشتی', 'beans':'لوبیا چیتی', 'fresh':'گوجهٔ رسیده', 'half':'نصف مقدار پایه', 'fat':'چربی سر دیگ'},
    {'egg':'eggs', 'mother':'Prepared mother base', 'onion':'yellow onion', 'sausage':'meat sausage', 'beans':'pinto beans', 'fresh':'Ripe tomatoes', 'half':'half the classic', 'fat':'Fat from chilled'}]):
    for variant in ['classic', 'shapouri', 'onion', 'sausage', 'fiery']:
        for base in (['fresh', 'half'] if variant == 'onion' else ['fresh', 'mother']):
            fats = ['regular', 'dizi', 'stock'] if base == 'fresh' and variant in ['classic','shapouri','fiery'] else ['regular']
            for fat in fats:
                text = '\n'.join(r['text'] for r in rows if visible(r,variant,base,fat))
                assert words['egg'] in text
                assert (words['mother'] in text) == (base == 'mother'), (variant,base,fat,text)
                for v, word in [('onion','onion'),('sausage','sausage'),('shapouri','beans')]:
                    assert (words[word] in text) == (variant == v), (variant,base,fat,word)
                assert (words['fresh'] in text) == (base == 'fresh' and variant in ['classic','shapouri','fiery'])
                assert (words['half'] in text) == (base == 'half')
                assert (words['fat'] in text) == (fat == 'dizi')
# Keep the complete supplied Persian document available in-page in both languages,
# with the added safety notices clearly distinct from the original file.
for folder in ('recipes', 'en/recipes'):
    page = (ROOT / folder / 'iranian-coffeehouse-omelette.html').read_text(encoding='utf-8')
    assert '<details class="research-original">' in page
    for fragment in ('اسرارِ پشتِ پردهٔ استادکاران', 'پختِ دیگی و ماندگاریِ چندماهه',
                     'عمل‌آوری روغن دنبه', 'چایِ قهوه‌خانه‌ایِ لب‌سوز',
                     'کارتِ عملیاتیِ سریعِ پای گاز', '۴ تا ۶ ماه'):
        assert fragment in page, (folder, fragment)
    assert 'ایمنی مایهٔ مادر' in page
assert 'مرجع این غذا را غذایی نان‌محور می‌داند' not in (ROOT / 'recipes/iranian-coffeehouse-omelette.html').read_text(encoding='utf-8')
english_page = (ROOT / 'en/recipes/iranian-coffeehouse-omelette.html').read_text(encoding='utf-8')
translation = (ROOT / 'references/iranian-coffeehouse-omelette-research.en.md').read_text(encoding='utf-8')
assert '<div class="research-translation-body">' in english_page
for fragment in ('The Four-Egg Ratio', 'Troubleshooting: The Old Cook', 'Rendering Tail Fat',
                 'A Standalone Coffeehouse Mother Base', 'Four Traditional Garage and Bazaar Variations',
                 'Scalding-Hot Ruby Coffeehouse Tea', 'Quick stove-side timeline', '4–6 months'):
    assert fragment in translation and fragment in english_page, fragment
assert translation.count('## ') >= 12
assert 'research.en.md' in (ROOT / 'sw.js').read_text()
print('Omelette ingredient branches, research and bilingual parity passed')

# The optional first cooking step belongs only to the three styles that need it.
# The embedded Persian research is kept as semantic lists and RTL tables in both pages.
import re
for folder in ('recipes', 'en/recipes'):
    html = (ROOT / folder / 'iranian-coffeehouse-omelette.html').read_text(encoding='utf-8')
    assert '<ol class="steps"><li data-variants="onion sausage fiery">' in html
    assert '<p data-variants="classic shapouri">' not in html
    body = html.split('<div lang="fa" dir="rtl" class="research-original-body">', 1)[1].split('</div></details>', 1)[0]
    assert 'style="text-align: left;"' not in body
    assert not re.search(r'(?m)^\s*(?:\* |[1-9]\. )', body), folder
    equipment = body.split('<h4>۳. تجهیزات مورد نیاز', 1)[1].split('<h4>۴. مواد اولیه', 1)[0]
    assert equipment.count('<ul><li><em>دلیل ') == 4
    for phrase in ('ایمنی نگهداری', 'ایمنی مایهٔ مادر', '۶ قانونِ طلایی', 'فرمول اجرا روی پایهٔ ۴ تخم‌مرغ'):
        assert phrase in body, (folder, phrase)
print('Omelette optional steps and Persian research markup passed')

# Editorial polish: the English archive is optional, while its safety notes remain.
english = (ROOT / 'en/recipes/iranian-coffeehouse-omelette.html').read_text(encoding='utf-8')
assert '<details class="research-original" open>' not in english
assert 'Grated ripe tomato (about <span data-scale-quantity>100</span> g)' in english
assert 'source gives no weight' not in english
assert 'qahvekhanehs' in english and 'roghan-e Kermanshahi' in english
for warning in ('not independently verified', 'Neither seed removal', '160°F / 71°C', '3–4 days'):
    assert warning in english
print('English archive, cultural context and safety notes passed')

# The English voice stays consistent without weakening the archive's safety guidance.
assert 'A real-deal Iranian coffeehouse skillet' in english
assert 'Easy now—it’s served scalding hot.' in english
assert 'As the old coffeehouse lore goes' in english
assert 'The source claims' not in english and 'source gives no weight' not in english
print('English coffeehouse voice passed')
