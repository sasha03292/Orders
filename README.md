# Orders Management System

## Project Description

Orders Management System is a Python application designed to manage customer orders for a furniture manufacturing business.

The application provides a command-line interface (CLI) for creating, viewing, searching, editing, filtering, and deleting orders. It also supports saving and loading order data using JSON.

## Features

- Add new customer orders.
- Display all existing orders.
- Search orders by customer name.
- Filter orders by status.
- Edit order materials.
- Delete orders.
- Calculate the total order price.
- Update and validate order statuses.
- Save and load orders using JSON storage.
- Automatically load saved orders when the application starts.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- Unittest
- Git

## Project Structure

```text
Orders/
│
├── data/
│   └── orders.json
│
├── docs/
│   ├── activity.puml
│   ├── class_diagram.puml
│   ├── manual_tests.md
│   └── use_case.puml
│
├── src/
│   └── orders/
│       ├── __init__.py
│       ├── customer.py
│       ├── main.py
│       ├── material.py
│       ├── order.py
│       ├── order_service.py
│       └── storage.py
│
├── tests/
│   └── test_orders.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone or download the project.
2. Open the project directory in a terminal.
3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

## Running the Application

Run the following command from the project root directory:

```bash
python -m src.orders.main
```

## Application Menu

The application provides the following options:

1. Add order
2. Show all orders
3. Search order by customer
4. Filter orders by status
5. Edit order
6. Delete order
7. Exit

## Order Statuses

Orders can have one of four statuses:

- New
- In Progress
- Completed
- Cancelled

The application validates status updates to prevent invalid values.

## Data Storage

Order information is stored in:

```text
data/orders.json
```

The application automatically loads saved orders when it starts and saves changes after adding, editing, or deleting orders.

## Running Tests

To run the automated unit tests, execute:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Order creation
- Total price calculation
- Finding and deleting orders
- Updating order materials
- Filtering orders by status
- Searching by customer name
- Updating order status

## Documentation

The `docs/` directory contains UML diagrams and manual testing documentation:

- `activity.puml` — Activity Diagram
- `class_diagram.puml` — Class Diagram
- `use_case.puml` — Use Case Diagram
- `manual_tests.md` — Manual Testing Documentation

## Author

Python Orders Management System Project