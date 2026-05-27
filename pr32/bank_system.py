class BankAccount:
    def __init__(self, account_type: str, balance: float):
        self.account_type = account_type
        self.balance = balance

    def transfer(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Сума переказу повинна бути більшою за нуль.")

        if amount > self.balance:
            raise ValueError("Недостатньо коштів на рахунку.")

        if self.account_type == "VIP":
            cashback = amount * 0.01
            self.balance = self.balance - amount + cashback
        else:
            self.balance -= amount

        return True