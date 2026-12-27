"""Keep the Chile guide tied to sauces that contain chile pepper ingredients."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
expected = {'all', 'blackened-ranch', 'honey-bbq', 'spicy-ketchup', 'fire', 'kfc', 'hot-honey'}
for prefix in ('', 'en/'):
    html = (ROOT / prefix / 'recipes/fast-food-sauce-copycat-collection.html').read_text()
    selector = re.search(r'body(:not\(\[data-sauce="[^"]+"\]\))+ \.chile-guide-only\{display:none!important\}', html)
    assert selector, prefix
    assert set(re.findall(r'data-sauce="([^"]+)"',selector.group())) == expected
    assert 'class="chile-guide-only" href="#chile-guide"' in html
    assert 'class="phase chile-guide-only" id="chile-guide"' in html
    assert '.toc a.en{display:inline-flex;align-items:center}' in html
    assert '<strong class="en">Caramelized Onion Patty Melt Sauce</strong>' in html
    assert 'class="only-sauce s-patty-melt en" href="#patty-melt">Caramelized Onion Patty Melt Sauce</a>' in html
print('Chile guide visibility rules and bilingual TOC alignment passed')
