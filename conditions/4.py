first = input()
second = input()
third = input()

words = first == 'раз' and second == 'два' and third == 'три'
numbers = first == '1' and second == '2' and third == '3'

if words or numbers:
    print('ГОРИ')
else:
    print('НЕ ГОРИ')
