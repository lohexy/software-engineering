import time

# НЕЕФЕКТИВНИЙ КОД
#
# def find_duplicates_inefficient(data):
#     """
#     Пошук дублікатів у списку.
#     Складність: O(n^2) — вкладені цикли.
#
#     Чому це погано:
#     Для кожного елемента програма знову і знову перебирає весь залишок
#     списку. Якщо у списку 10 000 елементів, програма виконає близько
#     50 000 000 операцій порівняння, що призведе до зависання процесора.
#     """
#     duplicates = []
#     for i in range(len(data)):
#         for j in range(i + 1, len(data)):
#             if data[i] == data[j]:
#                 if data[i] not in duplicates:
#                     duplicates.append(data[i])
#     return duplicates



# ОПТИМІЗОВАНИЙ КОД
def find_duplicates_efficient(data):
    seen = set()
    duplicates = set()
    for item in data:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)


if __name__ == "__main__":
    test_data = list(range(5000)) + [42, 999, 42]

    print("Запуск оптимізованої функції...")
    start = time.time()
    result = find_duplicates_efficient(test_data)
    end = time.time()

    print(f"Знайдені дублікати: {result}")
    print(f"Час виконання: {end - start:.6f} секунд.")
    print("\n(Неефективний код закоментований у верхній частині файлу, щоб не перевантажувати процесор)")