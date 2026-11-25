from .customer import Customer
from .material import Material
from .order import Order
from .order_service import OrderService


def main():
    customer = Customer(
        1, "Oleksandr", "+420123456789", "test@gmail.com"
    )

    material1 = Material(1, "Wood", 1500)
    material2 = Material(2, "Metal", 800)

    order = Order(1, customer, [material1, material2])

    service = OrderService()
    service.add_order(order)

    print("ORDERS SYSTEM")
    print("--------------------")
    print(customer.get_info())
    print("--------------------")
    print("Order ID:", order.order_id)
    print("Total:", order.calculate_total(), "CZK")
    print("Status:", order.status)


if __name__ == "__main__":
    main()