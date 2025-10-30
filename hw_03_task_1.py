from datetime import datetime

def get_days_from_today(date):
    try:
        # Перетворення рядка у формат datetime
        target_date = datetime.strptime(date, '%Y-%m-%d').date()
        # Поточна дата
        today = datetime.today().date()
        # Різниця між датами (у днях)
        delta = today - target_date
        return delta.days
    except ValueError:
        return "Невірний формат дати. Використовуйте формат 'РРРР-ММ-ДД'."

print(get_days_from_today("2021-10-09"))

# Від’ємне число (ця дата ще не настала)
print(get_days_from_today("2025-12-31"))

# Невірний формат дати
print(get_days_from_today("2025"))