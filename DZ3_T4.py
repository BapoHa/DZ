import re


def normalize_phone(phone_number):
    cleaned = re.sub(r"[^\d+]", "", phone_number) # remove all except digits and '+' 

    if cleaned.startswith("+"):
        return cleaned          
    elif cleaned.startswith("380"):
        return "+" + cleaned    # add '+'
    else:
        return "+38" + cleaned  # add UA code


count = int(input("Скільки номерів потрібно обробити: "))

raw_numbers = []
for i in range(count):
    num = input(f"Введіть номер {i + 1}: ")
    raw_numbers.append(num)

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]

print("\nНормалізовані номери телефонів для SMS-розсилки:")
print(sanitized_numbers)
