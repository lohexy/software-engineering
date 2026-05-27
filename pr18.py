
class PowerTooHighError(Exception):
    pass

def run_calculator():
    print("Програма запущена")
    try:
        num1 = float(input("Введіть перше число: "))
        operator = input("Введіть дію (+, -, *, /, **): ")
        num2 = float(input("Введіть друге число: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
        elif operator == "**":
            if num2 > 100:
                raise PowerTooHighError("Степінь більше 100 занадто небезпечний для процесора!")
            result = num1 ** num2
        else:
            print("Помилка: Невідомий оператор")
            return

    except ValueError:
        print("Помилка: Ви ввели текст замість числа")
    except ZeroDivisionError:
        print("Помилка: На нуль ділити не можна")
    except PowerTooHighError as e:
        print(f"Помилка: {e}")
    except Exception as e:
        print(f"Сталася невідома помилка: {e}")
    else:
        print(f"Результат: {result}")
    finally:
        print("Робота завершена")


if __name__ == "__main__":
    run_calculator()