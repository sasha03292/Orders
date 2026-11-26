
# Design Pattern: Facade

## 1. Pattern Name
Facade

## 2. Purpose
The Facade pattern provides a simple interface to a complex subsystem.

## 3. Implementation
The OrderService class acts as a Facade in this project. It provides a single interface for managing furniture orders.

## 4. Main Operations
- add_order() - adds a new order.
- get_orders() - returns all orders.
- find_order() - searches for an order.
- update_order() - updates order materials.
- delete_order() - deletes an order.
- filter_by_status() - filters orders by status.
- search_orders() - searches orders by customer name.

## 5. Advantages
- Simplifies interaction with order management.
- Centralizes order operations.
- Makes the application easier to maintain.

## 6. Conclusion
The Facade pattern simplifies access to order management operations through the OrderService class.
