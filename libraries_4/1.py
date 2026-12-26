import re
import sys
try:
    from pymorphy2 import MorphAnalyzer
except ImportError:
    from pymorphy3 import MorphAnalyzer

morph = MorphAnalyzer()
verbs = {'видеть', 'увидеть', 'глядеть', 'примечать', 'узреть'}
count = 0
for word in re.findall('[а-яё]+', sys.stdin.read().lower()):
    if morph.parse(word)[0].normal_form in verbs:
        count += 1
print(count)
