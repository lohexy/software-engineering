def add_product(products):
    name = input("Введіть назву товару: ")
    price = float(input("Введіть ціну товару (грн): "))
    quantity = int(input("Введіть кількість: "))

    product = (name, price, quantity)
    products.append(product)
    print("Товар додано!\n")


def show_products(products):
    if not products:
        print("Список товарів порожній.\n")
        return

    print("\nСписок товарів:")
    for i, product in enumerate(products):
        print(
            f"{i+1}. Назва: {product[0]}, "
            f"Ціна: {product[1]} ₴, "
            f"Кількість: {product[2]}"
        )
    print()


def find_product(products):
    search_name = input("Введіть назву товару для пошуку: ")

    for product in products:
        if product[0].lower() == search_name.lower():
            print(
                f"Знайдено: {product[0]}, "
                f"Ціна: {product[1]} ₴, "
                f"Кількість: {product[2]}\n"
            )
            return

    print("Товар не знайдено.\n")


def filter_by_price(products):
    max_price = float(input("Введіть максимальну ціну (грн): "))
    filtered = [p for p in products if p[1] <= max_price]

    print(f"\nТовари з ціною до {max_price} ₴:")
    for product in filtered:
        print(
            f"Назва: {product[0]}, "
            f"Ціна: {product[1]} ₴, "
            f"Кількість: {product[2]}"
        )
    print()


def calculate_total(products):
    total = 0
    for product in products:
        total += product[1] * product[2]

    print(f"Загальна вартість всіх товарів: {total} ₴\n")


def main():
    products = []

    while True:
        print("Меню:")
        print("1 — Додати товар")
        print("2 — Показати всі товари")
        print("3 — Знайти товар")
        print("4 — Фільтр за ціною")
        print("5 — Загальна вартість")
        print("0 — Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            add_product(products)
        elif choice == "2":
            show_products(products)
        elif choice == "3":
            find_product(products)
        elif choice == "4":
            filter_by_price(products)
        elif choice == "5":
            calculate_total(products)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір!\n")


main()
