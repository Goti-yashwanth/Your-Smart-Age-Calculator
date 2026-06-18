from datetime import date

def calculate_age(birth_date):

    today = date.today()

    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        months -= 1
        days += 30

    if months < 0:
        years -= 1
        months += 12

    return years, months, days


def total_days_lived(birth_date):

    return (date.today() - birth_date).days


def total_months_lived(birth_date):

    years, months, days = calculate_age(birth_date)

    return years * 12 + months


def total_weeks_lived(birth_date):

    return total_days_lived(birth_date) // 7


def total_hours_lived(birth_date):

    return total_days_lived(birth_date) * 24


def next_birthday_countdown(birth_date):

    today = date.today()

    next_birthday = date(
        today.year,
        birth_date.month,
        birth_date.day
    )

    if next_birthday < today:

        next_birthday = date(
            today.year + 1,
            birth_date.month,
            birth_date.day
        )

    return (next_birthday - today).days


def zodiac_sign(day, month):

    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries ♈"

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus ♉"

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini ♊"

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer ♋"

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo ♌"

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo ♍"

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra ♎"

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio ♏"

    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius ♐"

    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn ♑"

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius ♒"

    else:
        return "Pisces ♓"