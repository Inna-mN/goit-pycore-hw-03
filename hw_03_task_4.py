from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        # Отримуємо дату народження з рядка
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)

        # Якщо день народження вже минув цього року — переносимо на наступний рік
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        # Обчислюємо кількість днів до дня народження
        days_until_birthday = (birthday_this_year - today).days

        # Якщо день народження — у межах 7 днів включно
        if 0 <= days_until_birthday <= 7:
            congratulation_date = birthday_this_year

            # Якщо випадає на суботу (5) або неділю (6) — переносимо на понеділок
            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)

            # Додаємо результат у список
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays
    
users = [
    {"name": "John Doe", "birthday": "1985.10.01"},
    {"name": "John Doe", "birthday": "1985.11.01"},
    {"name": "Jane Smith", "birthday": "1990.11.03"}
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)


