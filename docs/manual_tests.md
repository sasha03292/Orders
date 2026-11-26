
# Manual Testing

| ID | Test | Preconditions | Steps / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| 1 | Add order | Application started | Enter customer and materials | Order is created | Order created successfully | PASS |
| 2 | Show orders | At least one order exists | Select Show all orders | All orders are displayed | Orders displayed | PASS |
| 3 | Search customer | Customer exists | Search by customer name | Matching order is displayed | Order found | PASS |
| 4 | Search unknown customer | Application started | Search for unknown name | No matching orders found | No orders found | PASS |
| 5 | Filter by status | Orders exist | Select status New | Only matching orders are displayed | Orders filtered | PASS |
| 6 | Filter unknown status | Orders exist | Enter unknown status | No matching orders found | No orders found | PASS |
| 7 | Edit order | Order exists | Change order materials | Order is updated | Order updated | PASS |
| 8 | Delete order | Order exists | Enter order ID | Order is deleted | Order deleted | PASS |
| 9 | Delete unknown order | Application started | Enter unknown ID | Deletion is rejected | Deletion rejected | PASS |
| 10 | Calculate cost | Order has materials | Calculate order total | Correct total is displayed | Total calculated | PASS |
| 11 | Save and reload | Order exists | Exit and restart application | Saved order is loaded | Order loaded | PASS |
| 12 | Exit application | Application started | Select Exit | Application closes | Application closed | PASS |
