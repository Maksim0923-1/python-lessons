try:
    from pymorphy2 import MorphAnalyzer
except ImportError:
    from pymorphy3 import MorphAnalyzer

morph = MorphAnalyzer()
word = morph.parse(input())[0]
cases = {'nomn': 'Именительный', 'gent': 'Родительный',
         'datv': 'Дательный', 'accs': 'Винительный',
         'ablt': 'Творительный', 'loct': 'Предложный'}

if word.tag.POS != 'NOUN':
    print('Не существительное')
else:
    for number, title in [('sing', 'Единственное'), ('plur', 'Множественное')]:
        print(title, 'число:')
        for case, name in cases.items():
            form = word.inflect({number, case})
            print(name, 'падеж:', form.word if form else '-')
