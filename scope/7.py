def setup_profile(name, vacation_dates):
    global employee, dates
    employee = name
    dates = vacation_dates


def print_application_for_leave():
    print(f'Заявление на отпуск в период {dates}. {employee}')


def print_holiday_money_claim(amount):
    print(f'Прошу выплатить {amount} отпускных денег. {employee}')


def print_attorney_letter(to_whom):
    print(f'На время отпуска в период {dates} моим заместителем')
    print(f'назначается {to_whom}. {employee}')
