class Material:
    def __init__(self, material_id, name, price):
        self.material_id = material_id
        self.name = name
        self.price = price

    def get_info(self):
        return f"{self.name} - {self.price} CZK"