heard = set()


def parrot(phrase):
    if phrase in heard:
        print(phrase)
    else:
        heard.add(phrase)
