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