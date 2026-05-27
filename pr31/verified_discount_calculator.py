class DiscountCalculator:
    def __init__(self) -> None:
        self.current_rate: float = 0.05

    def calculate_discount(self, price: float, user_age: int) -> float:
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною.")
        if user_age < 0 or user_age > 120:
            raise ValueError("Вказано некоректний вік.")

        if user_age > 60:
            return price * 0.15

        return price * self.current_rate