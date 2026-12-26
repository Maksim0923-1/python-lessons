try:
    from pymorphy2 import MorphAnalyzer
except ImportError:
    from pymorphy3 import MorphAnalyzer

morph = MorphAnalyzer()
word = morph.parse(input())[0]
if word.tag.POS not in ('VERB', 'INFN'):
    print('Не глагол')
else:
    print('Прошедшее время:')
    for tag in ('masc', 'femn', 'neut', 'plur'):
        form = word.inflect({'past', tag})
        print(form.word if form else '-')
    print('Настоящее время:')
    for person in ('1per', '2per', '3per'):
        for number in ('sing', 'plur'):
            form = word.inflect({'pres', person, number})
            print(form.word if form else '-')
