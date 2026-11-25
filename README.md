
# Orders Management System

## Project Description
A Python application for managing furniture manufacturing orders.

## Main Classes
- Customer: stores customer information.
- Material: stores materials and their prices.
- Order: stores order information and calculates total cost.
- OrderService: manages orders, searching, filtering and deleting.

## Features
- Add orders.
- Display all orders.
- Search orders by customer name.
- Filter orders by status.
- Update order materials.
- Delete orders.
- Calculate order costs.

## Technologies
- Python 3.14
- Git
- unittest

## Running the Application
```bash
python -m src.orders.main
```

## Running Tests
```bash
python -m unittest discover -s tests -v
```

## Automated Tests
The project contains 7 automated tests.
