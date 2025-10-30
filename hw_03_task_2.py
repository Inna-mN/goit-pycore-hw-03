import random

def get_numbers_ticket(min, max, quantity):
    # Перевірка вхідних даних
    if not (1 <= min <= max <= 1000) or not (0 < quantity <= (max - min + 1)):
        return []
    
    # Генерація унікальних випадкових чисел
    numbers = random.sample(range(min, max + 1), quantity)
    
    # Повертаємо відсортований список
    return sorted(numbers)

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)
