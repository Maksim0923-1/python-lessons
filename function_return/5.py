def number_in_english(number):
    small = [
        'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven',
        'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
        'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'
    ]
    tens = [
        '', '', 'twenty', 'thirty', 'forty', 'fifty',
        'sixty', 'seventy', 'eighty', 'ninety'
    ]

    result = ''
    if number >= 100:
        result = small[number // 100] + ' hundred'
        number %= 100
        if number == 0:
            return result
        result += ' and '

    if number < 20:
        return result + small[number]

    result += tens[number // 10]
    if number % 10 != 0:
        result += ' ' + small[number % 10]
    return result
