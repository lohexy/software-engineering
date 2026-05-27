import pytest
from bank_system import BankAccount

def test_standard_account_success():
    account = BankAccount(account_type="Standard", balance=1000.0)
    result = account.transfer(200.0)
    assert result is True
    assert account.balance == 800.0

def test_standard_account_insufficient_funds():
    account = BankAccount(account_type="Standard", balance=100.0)
    with pytest.raises(ValueError, match="Недостатньо коштів на рахунку."):
        account.transfer(150.0)


def test_vip_account_with_cashback():
    account = BankAccount(account_type="VIP", balance=1000.0)
    result = account.transfer(500.0)
    assert result is True
    assert account.balance == 505.0


def test_transfer_zero_amount():
    account = BankAccount(account_type="Standard", balance=500.0)
    with pytest.raises(ValueError, match="Сума переказу повинна бути більшою за нуль."):
        account.transfer(0)

def test_transfer_negative_amount():
    account = BankAccount(account_type="Standard", balance=500.0)
    with pytest.raises(ValueError, match="Сума переказу повинна бути більшою за нуль."):
        account.transfer(-50.0)