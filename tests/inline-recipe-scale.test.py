from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECIPES = {
    'harira': (['۳', '۷۱۰', '۸٫۵'], ['3', '710', '8.5']),
    'lemon-chicken-orzo-soup': (['۲', '۶', '¼'], ['2', '6', '¼']),
    'homemade-ricotta': (['¼'], ['¼']),
    'italian-seasoning': (['۱', '½', '¼'], ['1', '½', '¼']),
    'poolish-pizza-dough': (['۲۰۰', '۳۰۰', '۵۰۰'], ['200', '300', '500']),
    'sourdough': (['۳۰۰', '۴۰۰', '۸'], ['300', '400', '8']),
    'low-calorie-high-protein-double-smash-cheeseburger': (['۶۸۰', '۸', '۴'], ['680', '8', '4']),
    'chicken-alfredo-garlic-bread': (['۲۱۰', '۳۰'], ['210', '30']),
    'chicken-65': (['۲', '۳'], ['1', '½']),
    'perfect-pancakes': (['۳۸۶', '۳۰۰', '۳۵'], ['386', '300', '35']),
    'lacto-fermented-pizza-sauce': (['۱۰۰۰', '۲۰'], ['1000', '20']),
    'bellyfull-chicken-alfredo': (['۴۲۰', '۶۰'], ['420', '60']),
    'chicken-mushroom-alfredo': (['۴۲۰', '۶۰'], ['420', '60']),
}

class Quantities(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.values = []
    def handle_starttag(self, tag, attrs):
        if self.depth:
            self.depth += 1
        elif dict(attrs).get('data-scale-quantity') is not None or any(k == 'data-scale-quantity' for k, _ in attrs):
            self.depth = 1
    def handle_endtag(self, tag):
        if self.depth:
            self.depth -= 1
    def handle_data(self, data):
        if self.depth:
            self.values.append(data.strip())

for name, langs in RECIPES.items():
    for folder, expected in zip(('recipes', 'en/recipes'), langs):
        p = Quantities()
        p.feed((ROOT / folder / f'{name}.html').read_text(encoding='utf-8'))
        for value in expected:
            assert value in p.values, (name, folder, value, p.values)
        # Scaling annotations must contain quantities, never temperatures or time units.
        assert all('°' not in value and 'دقیقه' not in value and 'minute' not in value for value in p.values)
print('Audited inline scaling markers present in both languages')

# Per-package examples and per-patty weights must stay fixed while the batch scales.
for folder, anchor in [('recipes', 'فرمول هر بسته‌ی ۲۰۰ گرمی'), ('en/recipes', 'Per 200 g Pack Formula')]:
    html = (ROOT / folder / 'chicken-mushroom-alfredo.html').read_text(encoding='utf-8')
    section = html.split(anchor, 1)[1].split('</li>', 1)[0]
    assert 'data-scale-quantity' not in section, folder
for folder, per_piece in [('recipes', 'بخش ۳ اونسی (۸۵ گرمی)'), ('en/recipes', '3-ounce (85 g) portions')]:
    html = (ROOT / folder / 'low-calorie-high-protein-double-smash-cheeseburger.html').read_text(encoding='utf-8')
    assert per_piece in html
print('Per-pack examples and per-piece weights remain fixed')

# Batch totals scale independently of fixed temperatures and per-pizza weights.
for prefix in ('', 'en/'):
    caesar = (ROOT / prefix / 'recipes/classic-caesar-salad.html').read_text()
    detroit = (ROOT / prefix / 'recipes/detroit-style-pizza.html').read_text()
    stuffed = (ROOT / prefix / 'recipes/stuffed-crust-pizza.html').read_text()
    neapolitan = (ROOT / prefix / 'recipes/neapolitan-pizza.html').read_text()
    for page in (caesar, detroit, stuffed, neapolitan):
        assert page.count('data-scale-quantity') >= 10
    assert ('360 g / 1½ cups' in detroit if prefix else '۳۶۰ گرم' in detroit)
    assert ('438 g' in stuffed if prefix else '۴۳۸ گرمی' in stuffed)
    assert ('270 g' in neapolitan if prefix else '۲۷۰ گرمی' in neapolitan)
    assert ('<span data-scale-quantity>221</span>' in neapolitan if prefix else '<span data-scale-quantity>۲۲۱</span>' in neapolitan)
print('Pizza batch quantities and fixed per-piece weights covered')

for prefix in ('', 'en/'):
    pizza = (ROOT / prefix / 'recipes/neapolitan-pizza.html').read_text()
    tuna = (ROOT / prefix / 'recipes/tunakado.html').read_text()
    bacon = (ROOT / prefix / 'recipes/porchetta-bacon.html').read_text()
    if prefix:
        assert '<span data-scale-quantity>400</span> g firm' in pizza
        assert '<span data-scale-quantity>60</span> to <span data-scale-quantity>80</span> g' in pizza
        assert '<span data-scale-quantity>30</span> g washed' in tuna
        assert '<span data-scale-quantity>5.0</span> grams' in bacon
        assert '<span data-scale-quantity>5</span> g Prague' in bacon
    else:
        assert '<span data-scale-quantity>۴۰۰</span> گرم گوجه' in pizza
        assert '<span data-scale-quantity>۶۰</span> الی <span data-scale-quantity>۸۰</span> گرم' in pizza
        assert '<span data-scale-quantity>۳۰</span> گرم برگ ریحان' in tuna
        assert bacon.count('<span data-scale-quantity>۵</span> گرم') >= 2
print('Pizza sauces, tuna pesto and curing quantities covered')

for prefix in ('', 'en/'):
    burrito = (ROOT / prefix / 'recipes/modular-burrito-encyclopedia.html').read_text()
    burger = (ROOT / prefix / 'recipes/grand-unified-burger.html').read_text()
    pizza = (ROOT / prefix / 'recipes/neapolitan-pizza.html').read_text()
    tuna = (ROOT / prefix / 'recipes/tunakado.html').read_text()
    guide = (ROOT / prefix / 'recipes/pizza-toppings.html').read_text()
    assert '<table class="ing" data-no-scale>' in burrito
    assert burrito.count('data-scale-quantity') > 100
    assert 'data-no-scale' in tuna and 'data-no-scale' in pizza
    assert '<div class="ing-card" data-no-scale>' in guide
    assert ('160°F (71°C)' in burger if prefix else '۷۱ درجهٔ سانتی‌گراد (۱۶۰°F)' in burger)
    assert ('<span data-scale-quantity>385</span>' in burger if prefix else '<span data-scale-quantity>۳۸۵</span>' in burger)
assert '!tn.parentElement.closest("[data-no-scale]")' in (ROOT / 'assets/app.js').read_text()
print('Modular batches, fixed per-piece tables and safe ground-beef temperatures covered')
for prefix in ('', 'en/'):
    pinwheels = (ROOT / prefix / 'recipes/sausage-cheese-pinwheels.html').read_text()
    sauces = (ROOT / prefix / 'recipes/fast-food-sauce-copycat-collection.html').read_text()
    assert 'data-no-scale' in pinwheels
    assert ('Serves <span data-scale-quantity>12</span>' in sauces if prefix else '<span data-scale-quantity>۱۲</span> سرو' in sauces)
print('Serving yields and fixed package sizes covered')
assert 'cookbook:scale' in (ROOT / 'assets/app.js').read_text()
for prefix in ('', 'en/'):
    burger = (ROOT / prefix / 'recipes/grand-unified-burger.html').read_text()
    assert "document.addEventListener('cookbook:scale'" in burger
    assert 'renderStats(currentMode)' in burger
print('Interactive burger mode and portion scale stay synchronized')
