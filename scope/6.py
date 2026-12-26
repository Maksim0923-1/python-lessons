translated_text = ''


def translate(text):
    global translated_text
    result = ''
    for letter in text:
        if letter.isspace():
            result += ' '
        elif letter.isalpha() and letter.lower() not in 'аеёиоуыэюя':
            result += letter
    translated_text = ' '.join(result.split())
