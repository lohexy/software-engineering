import os  # Статичний аналізатор підсвітить: імпорт додано, але ніде не використано


class discount_calculator:  # Порушення PEP 8: назва класу має бути з великої літери (CamelCase)
    def __init__(self):
        self.current_rate = 0.05

    def CalculateDiscount(self, price, user_age):  # Порушення PEP 8: назва методу має бути в snake_case
        # Потенційний баг: якщо price або user_age прийдуть у вигляді тексту (str),
        # код впаде прямо під час виконання, бо немає статичної перевірки типів.
        if user_age > 60:
            return price * 0.15

        return price * self.current_rate

    def unused_method(self):
        unused_var = 42  # Мертвий код
        return None