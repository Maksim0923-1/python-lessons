def encrypt_caesar(msg, shift=3):
    alphabet = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
    result = ''

    for letter in msg:
        if letter.lower() not in alphabet:
            result += letter
            continue

        index = alphabet.index(letter.lower())
        new_letter = alphabet[(index + shift) % len(alphabet)]
        if letter.isupper():
            new_letter = new_letter.upper()
        result += new_letter

    return result


def decrypt_caesar(msg, shift=3):
    return encrypt_caesar(msg, -shift)
