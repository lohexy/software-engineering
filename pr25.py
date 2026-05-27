import unittest
from unittest.mock import Mock, patch

class DatabaseConnector:

    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True
        return True

    def save_order(self, order_id, data):
        if not self.connected:
            raise ConnectionError("Немає підключення до бази даних!")
        return {"status": "saved", "order_id": order_id, "data": data}


class ExternalPaymentGateway:

    def __init__(self, api_url):
        self.api_url = api_url

    def process_payment(self, amount):
        return True


class OrderService:

    def __init__(self, db: DatabaseConnector, payment_gateway: ExternalPaymentGateway):
        self.db = db
        self.payment_gateway = payment_gateway

    def create_and_pay_order(self, order_id, amount, customer_data):
        self.db.connect()
        saved_db_record = self.db.save_order(order_id, customer_data)

        payment_status = self.payment_gateway.process_payment(amount)

        if saved_db_record and payment_status:
            return {"status": "SUCCESS", "order_id": order_id}
        return {"status": "FAILED"}



class TestSystemIntegration(unittest.TestCase):

    def setUp(self):
        self.db = DatabaseConnector()
        self.gateway = ExternalPaymentGateway(api_url="https://api.payments.com/v1")
        self.order_service = OrderService(db=self.db, payment_gateway=self.gateway)

    def test_successful_order_lifecycle_integration(self):
        order_id = 101
        amount = 2500
        customer_data = {"name": "Олексій", "email": "alex@email.com"}

        result = self.order_service.create_and_pay_order(order_id, amount, customer_data)

        self.assertEqual(result["status"], "SUCCESS")
        self.assertEqual(result["order_id"], order_id)
        self.assertTrue(self.db.connected, "БД повинна бути підключена в процесі")

    @patch.object(ExternalPaymentGateway, 'process_payment')
    def test_integration_failure_external_api(self, mock_payment):
        mock_payment.return_value = False
        order_id = 102
        amount = 500
        customer_data = {"name": "Марія", "email": "maria@email.com"}

        result = self.order_service.create_and_pay_order(order_id, amount, customer_data)

        self.assertEqual(result["status"], "FAILED", "Система має коректно обробити відмову шлюзу")


if __name__ == "__main__":
    print("Запуск автоматизованих інтеграційних тестів...")
    unittest.main()