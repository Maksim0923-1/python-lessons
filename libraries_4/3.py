try:
    from pymorphy2 import MorphAnalyzer
except ImportError:
    from pymorphy3 import MorphAnalyzer

morph = MorphAnalyzer()
bottle = morph.parse('бутылка')[0]
for n in range(99, 0, -1):
    print('В холодильнике', n, bottle.make_agree_with_number(n).word, 'кваса.')
    print('Возьмём одну и выпьем.')
    left = bottle.make_agree_with_number(n - 1).word
    verb = 'Осталась' if left == 'бутылка' else 'Осталось'
    print(verb, n - 1, left, 'кваса.')
