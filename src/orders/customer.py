
class Customer:
    def __init__(self, customer_id, name, phone, email):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email

    def get_info(self):
        return (
            f"ID: {self.customer_id}\n"
            f"Name: {self.name}\n"
            f"Phone: {self.phone}\n"
            f"Email: {self.email}"
        )

    def __str__(self):
        return f"{self.name} ({self.phone})"
