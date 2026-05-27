from datetime import datetime


def get_days_from_today(date):
    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"Невірний формат дати '{date}'. Очікується РРРР-ММ-ДД.")

    today = datetime.today().date()
    delta = today - given_date
    return delta.days


while True:
    user_date = input("Введіть дату (РРРР-ММ-ДД) або 'exit' для завершення програми: ").strip()

    if user_date.lower() == "exit":
        break

    try:
        result = get_days_from_today(user_date)
        print("Різниця у днях:", result)
    except ValueError as e:
        print("[Помилка]", e)
