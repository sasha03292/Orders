
import json
from pathlib import Path

from src.orders.customer import Customer
from src.orders.material import Material
from src.orders.order import Order


DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "orders.json"


def save_orders(orders):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    data = []

    for order in orders:
        data.append({
            "order_id": order.order_id,
            "customer": {
                "customer_id": order.customer.customer_id,
                "name": order.customer.name,
                "phone": order.customer.phone,
                "email": order.customer.email
            },
            "materials": [
                {
                    "material_id": material.material_id,
                    "name": material.name,
                    "price": material.price
                }
                for material in order.materials
            ],
            "status": order.status
        })

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_orders():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not load saved orders.")
        return []

    orders = []

    for item in data:
        customer_data = item["customer"]

        customer = Customer(
            customer_data["customer_id"],
            customer_data["name"],
            customer_data["phone"],
            customer_data["email"]
        )

        materials = [
            Material(
                material["material_id"],
                material["name"],
                material["price"]
            )
            for material in item["materials"]
        ]

        order = Order(
            item["order_id"],
            customer,
            materials
        )

        order.status = item["status"]
        orders.append(order)

    return orders
