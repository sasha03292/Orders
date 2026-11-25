class Order:
    def __init__(self, order_id, customer, materials):
        self.order_id = order_id
        self.customer = customer
        self.materials = materials
        self.status = "Нове замовлення"

    def calculate_total(self):
        return sum(material.price for material in self.materials)

    def update_status(self, new_status):
        self.status = new_status