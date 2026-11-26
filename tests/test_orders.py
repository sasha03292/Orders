
import unittest

from src.orders.customer import Customer
from src.orders.material import Material
from src.orders.order import Order
from src.orders.order_service import OrderService


class OrderTests(unittest.TestCase):

    def setUp(self):
        self.customer = Customer(
            1,
            "Alex",
            "123456789",
            "alex@example.com"
        )

        self.material = Material(1, "Wood", 1500)

        self.order = Order(
            1,
            self.customer,
            [self.material]
        )

        self.service = OrderService()

    def test_add_order(self):
        self.service.add_order(self.order)
        self.assertEqual(len(self.service.get_orders()), 1)

    def test_calculate_total(self):
        self.assertEqual(self.order.calculate_total(), 1500)

    def test_delete_order(self):
        self.service.add_order(self.order)
        result = self.service.delete_order(1)

        self.assertTrue(result)
        self.assertEqual(len(self.service.get_orders()), 0)

    def test_filter_by_status(self):
        self.service.add_order(self.order)
        result = self.service.filter_by_status("New")

        self.assertEqual(len(result), 1)

    def test_find_order(self):
        self.service.add_order(self.order)
        result = self.service.find_order(1)

        self.assertEqual(result, self.order)

    def test_search_orders(self):
        self.service.add_order(self.order)
        result = self.service.search_orders("Alex")

        self.assertEqual(len(result), 1)

    def test_update_order(self):
        self.service.add_order(self.order)

        new_material = Material(2, "Oak Wood", 2000)
        result = self.service.update_order(1, [new_material])

        self.assertTrue(result)
        self.assertEqual(self.order.calculate_total(), 2000)

    def test_update_status(self):
        self.order.update_status("In Progress")
        self.order.update_status("Completed")

        self.assertEqual(self.order.status, "Completed")

    def test_invalid_status_transition(self):
        with self.assertRaises(ValueError):
            self.order.update_status("Completed")


if __name__ == "__main__":
    unittest.main()
