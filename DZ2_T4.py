import random


def get_numbers_ticket(min, max, quantity):
    if min < 1 or max > 1000 or min > max or quantity < 1 or quantity > (max - min + 1):
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)


min_num  = int(input("Мінімальне число (≥ 1): "))
max_num  = int(input("Максимальне число (≤ 1000): "))
quantity = int(input("Кількість чисел: "))

result = get_numbers_ticket(min_num, max_num, quantity)

if result:
    print("Ваші лотерейні числа:", result)
else:
    print("[Помилка] Некоректні параметри. Перевірте введені значення.")
