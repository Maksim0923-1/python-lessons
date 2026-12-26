import secrets
import string


def generate_password(m):
    symbols = string.ascii_letters + string.digits
    for char in 'lI1oO0':
        symbols = symbols.replace(char, '')

    password = ''
    for i in range(m):
        password += secrets.choice(symbols)
    return password


def main(n, m):
    passwords = set()
    while len(passwords) < n:
        passwords.add(generate_password(m))
    return list(passwords)
