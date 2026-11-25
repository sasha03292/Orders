
import unittest

from src.orders.customer import Customer
from src.orders.material import Material
from src.orders.order import Order
from src.orders.order_service import OrderService


class OrderTests(unittest.TestCase):
    def setUp(self):
        self.customer = Customer(1, "Test", "123", "test@mail.com")
        self.material = Material(1, "Wood", 1500)
        self.order = Order(1, self.customer, [self.material])
        self.service = OrderService()

    def test_calculate_total(self):
        self.assertEqual(self.order.calculate_total(), 1500)

    def test_add_order(self):
        self.service.add_order(self.order)
        self.assertEqual(len(self.service.get_orders()), 1)

    def test_find_order(self):
        self.service.add_order(self.order)
        self.assertEqual(self.service.find_order(1), self.order)

    def test_delete_order(self):
        self.service.add_order(self.order)
        self.assertTrue(self.service.delete_order(1))
        self.assertEqual(len(self.service.get_orders()), 0)


if __name__ == "__main__":
    unittest.main()
