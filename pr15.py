def input_grades():
    grades = []
    print("Введіть оцінки.")
    print("Для завершення введення введіть слово 'стоп'.")

    while True:
        value = input("Оцінка: ")

        if value.lower() == "стоп":
            break

        if not value.isdigit():
            print("Помилка! Введіть число від 1 до 12 або 'stop'.")
            continue

        grade = int(value)

        if grade < 1 or grade > 12:
            print("Оцінка має бути від 1 до 12.")
        else:
            grades.append(grade)

    return grades


def calculate_average(grades):
    if len(grades) == 0:
        return 0
    return sum(grades) / len(grades)


def count_passed(grades):
    count = 0
    for grade in grades:
        if grade >= 4:  
            count += 1
    return count


def analyze_grades(grades):
    print("\nРезультати аналізу:")
    print("Кількість оцінок:", len(grades))
    print("Мінімальна оцінка:", min(grades))
    print("Максимальна оцінка:", max(grades))
    print("Середній бал:", round(calculate_average(grades), 2))
    print("Кількість прохідних оцінок (4–12):", count_passed(grades))


def main():
    grades = input_grades()

    if len(grades) == 0:
        print("\nОцінки не було введено.")
    else:
        analyze_grades(grades)


main()
