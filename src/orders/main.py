
from src.orders.customer import Customer
from src.orders.material import Material
from src.orders.order import Order
from src.orders.order_service import OrderService
from src.orders.storage import save_orders, load_orders


def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Enter a positive number.")
        except ValueError:
            print("Invalid input. Enter a number.")


def read_price(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Price cannot be negative.")
        except ValueError:
            print("Invalid price. Try again.")


def create_materials():
    materials = []
    material_id = 1

    while True:
        print(f"\nMaterial #{material_id}")

        name = input("Material name: ").strip()

        if not name:
            print("Material name cannot be empty.")
            continue

        price = read_price("Material price (CZK): ")

        materials.append(
            Material(material_id, name, price)
        )

        material_id += 1

        another = input("Add another material? (y/n): ").lower()

        if another != "y":
            break

    return materials


def show_order(order):
    print("\n" + "=" * 40)
    print(order.get_info())
    print("=" * 40)


def main():
    service = OrderService()
    service.orders = load_orders()

    print(
        f"\nLoaded {len(service.get_orders())} saved order(s)."
    )

    while True:
        print("\n========== ORDERS MANAGEMENT SYSTEM ==========")
        print("1. Add order")
        print("2. Show all orders")
        print("3. Search order by customer")
        print("4. Filter orders by status")
        print("5. Edit order")
        print("6. Delete order")
        print("7. Exit")
        print("=" * 48)

        choice = input("Choose option: ").strip()

        if choice == "1":
            print("\n--- ADD NEW ORDER ---")

            order_id = max(
                (order.order_id for order in service.get_orders()),
                default=0
            ) + 1

            customer = Customer(
                order_id,
                input("Customer name: ").strip(),
                input("Phone: ").strip(),
                input("Email: ").strip()
            )

            materials = create_materials()

            order = Order(order_id, customer, materials)

            service.add_order(order)
            save_orders(service.get_orders())

            print("\nOrder added successfully!")
            show_order(order)

        elif choice == "2":
            print("\n--- ALL ORDERS ---")

            orders = service.get_orders()

            if not orders:
                print("No orders available.")
            else:
                for order in orders:
                    print(
                        f"ID: {order.order_id} | "
                        f"Customer: {order.customer.name} | "
                        f"Total: {order.calculate_total():.2f} CZK | "
                        f"Status: {order.status}"
                    )

        elif choice == "3":
            print("\n--- SEARCH ORDER ---")

            name = input("Enter customer name: ").strip()
            results = service.search_orders(name)

            if results:
                for order in results:
                    show_order(order)
            else:
                print("No orders found.")

        elif choice == "4":
            print("\n--- FILTER ORDERS ---")

            for index, status in enumerate(Order.STATUSES, 1):
                print(f"{index}. {status}")

            status_number = read_int("Choose status: ")

            if 1 <= status_number <= len(Order.STATUSES):
                status = Order.STATUSES[status_number - 1]
                results = service.filter_by_status(status)

                if results:
                    for order in results:
                        show_order(order)
                else:
                    print("No orders found.")
            else:
                print("Invalid status selection.")

        elif choice == "5":
            print("\n--- EDIT ORDER ---")

            order_id = read_int("Enter order ID: ")
            order = service.find_order(order_id)

            if not order:
                print("Order not found.")
                continue

            show_order(order)

            print("\n1. Update materials")
            print("2. Update status")

            edit_choice = input("Choose option: ").strip()

            if edit_choice == "1":
                materials = create_materials()
                service.update_order(order_id, materials)
                save_orders(service.get_orders())
                print("Materials updated successfully!")

            elif edit_choice == "2":
                for index, status in enumerate(Order.STATUSES, 1):
                    print(f"{index}. {status}")

                status_number = read_int("Choose new status: ")

                if 1 <= status_number <= len(Order.STATUSES):
                    order.update_status(
                        Order.STATUSES[status_number - 1]
                    )
                    save_orders(service.get_orders())
                    print("Status updated successfully!")
                else:
                    print("Invalid status selection.")

            else:
                print("Invalid option.")

            show_order(order)

        elif choice == "6":
            print("\n--- DELETE ORDER ---")

            order_id = read_int("Enter order ID: ")

            if service.delete_order(order_id):
                save_orders(service.get_orders())
                print("Order deleted successfully!")
            else:
                print("Order not found.")

        elif choice == "7":
            print("\nThank you for using Orders Management System!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
