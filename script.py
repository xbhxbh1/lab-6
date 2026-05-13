salaries = [65000, 72000, 58000, 61000, 69000, 80000, 55000, 64000, 60000]

if len(salaries) < 9:
    print("Помилка: Працівників менше 9. Роботу завершено.")
else:
    avg_salary = sum(salaries) / len(salaries)
    print(f"Середня зарплата: {avg_salary:.2f} грн")


    pit_list = [s * 0.05 for s in salaries]

    total_salaries = sum(salaries)
    total_ssc = 8647 * 0.22 * len(salaries)

    print(f"Сума нарахованих зарплат: {total_salaries:.2f} грн")
    print(f"Загальний ПДФО (5%): {sum(pit_list):.2f} грн")
    print(f"Загальний ЄСВ: {total_ssc:.2f} грн")

    # Перевірка на 1200 євро (курс 51.4587)
    target_uah = 1200 * 51.4587
    is_compliant = avg_salary >= target_uah

    print(f"Вимога 1200 євро ({target_uah:.2f} грн): {'ВИКОНАНО' if is_compliant else 'НЕ ВИКОНАНО'}")

    # Штраф 13%
    penalty = 0 if is_compliant else total_salaries * 0.13
    if penalty > 0:
        print(f"Донарахування 13% ПДФО: {penalty:.2f} грн")

    total_expenses = total_salaries + total_ssc + penalty
    print(f"Загальні витрати підприємства: {total_expenses:.2f} грн")
