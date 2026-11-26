class Order:
    STATUSES = ["New", "In Progress", "Completed", "Cancelled"]

    ALLOWED_TRANSITIONS = {
        "New": ["In Progress", "Cancelled"],
        "In Progress": ["Completed", "Cancelled"],
        "Completed": [],
        "Cancelled": [],
    }

    def __init__(self, order_id, customer, materials):
        self.order_id = order_id
        self.customer = customer
        self.materials = materials
        self.status = "New"

    def calculate_total(self):
        return sum(material.price for material in self.materials)

    def update_status(self, new_status):
        if new_status not in self.STATUSES:
            raise ValueError("Invalid order status")

        if new_status == self.status:
            return

        allowed_statuses = self.ALLOWED_TRANSITIONS[self.status]

        if new_status not in allowed_statuses:
            raise ValueError(
                f"Cannot change status from {self.status} to {new_status}"
            )

        self.status = new_status

    def get_info(self):
        materials_info = "\n".join(
            material.get_info() for material in self.materials
        )

        return (
            f"Order ID: {self.order_id}\n"
            f"Customer: {self.customer.name}\n"
            f"Phone: {self.customer.phone}\n"
            f"Email: {self.customer.email}\n"
            f"Materials:\n{materials_info}\n"
            f"Total: {self.calculate_total()} CZK\n"
            f"Status: {self.status}"
        )