import re
import sys
try:
    from pymorphy2 import MorphAnalyzer
except ImportError:
    from pymorphy3 import MorphAnalyzer

morph = MorphAnalyzer()
counts = {}
for word in re.findall('[а-яё]+', sys.stdin.read().lower()):
    parsed = morph.parse(word)[0]
    if parsed.tag.POS == 'NOUN' and parsed.score > 0.5:
        noun = parsed.normal_form
        counts[noun] = counts.get(noun, 0) + 1

words = sorted(counts, key=lambda w: (counts[w], w), reverse=True)
print(*words[:10])
