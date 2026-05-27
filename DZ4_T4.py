from datetime import datetime, timedelta


def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming = []

    for user in users:
        try:
            birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        except ValueError:
            print(f"[Помилка] Невірний формат дати для '{user['name']}'. Пропускаємо.")
            continue

        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        delta_days = (birthday_this_year - today).days

        if 0 <= delta_days <= 6:
            hb_date = birthday_this_year

            if hb_date.weekday() == 5:    # saterday → monday
                hb_date += timedelta(days=2)
            elif hb_date.weekday() == 6:  # sunday → monday
                hb_date += timedelta(days=1)

            upcoming.append({
                "name": user["name"],
                "hb_date": hb_date.strftime("%Y.%m.%d")
            })

    return upcoming


count = int(input("Кількість співробітників: "))

users = []
for i in range(count):
    name     = input(f"\nІм'я співробітника {i + 1}: ")
    birthday = input(f"День народження {name} (РРРР.ММ.ДД): ")
    users.append({"name": name, "birthday": birthday})

upcoming = get_upcoming_birthdays(users)

print("\nСписок привітань на цьому тижні:")
if upcoming:
    for entry in upcoming:
        print(f"  {entry['name']} — {entry['hb_date']}")
else:
    print("  Найближчих днів народження немає.")
