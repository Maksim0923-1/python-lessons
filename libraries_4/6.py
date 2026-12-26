import sys
try:
    from pymorphy2 import MorphAnalyzer
except ImportError:
    from pymorphy3 import MorphAnalyzer

morph = MorphAnalyzer()
forms = {'masc': 'живой', 'femn': 'живая', 'neut': 'живое'}
for line in sys.stdin:
    word = morph.parse(line.strip())[0]
    if word.tag.POS != 'NOUN':
        print('Не существительное')
        continue
    if word.tag.number == 'plur':
        answer = 'живые'
    else:
        answer = forms.get(word.tag.gender, 'живое')
    if word.tag.animacy == 'anim':
        print(answer.capitalize())
    else:
        print('Не', answer)
