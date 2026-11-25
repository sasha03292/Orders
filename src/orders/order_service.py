
class OrderService:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

    def get_orders(self):
        return self.orders

    def find_order(self, order_id):
        for order in self.orders:
            if order.order_id == order_id:
                return order
        return None

    def delete_order(self, order_id):
        order = self.find_order(order_id)
        if order:
            self.orders.remove(order)
            return True
        return False

    def update_order(self, order_id, materials):
        order = self.find_order(order_id)
        if order:
            order.materials = materials
            return True
        return False

    def filter_by_status(self, status):
        return [
            order for order in self.orders
            if order.status.lower() == status.lower()
        ]

    def search_orders(self, customer_name):
        return [
            order for order in self.orders
            if customer_name.lower() in order.customer.name.lower()
        ]
