# E1.7: Bakery order report using loops and conditions
orders = [
    ["ORD-101", "Chocolate Cake", 2, "Paid"],
    ["ORD-102", "Vanilla Cupcake", 12, "Pending"],
    ["ORD-103", "Brownie", 8, "Paid"]
]

paidCount = 0
pendingCount = 0
totalItems = 0

print("Bakery Order Report")
print("------------------------------------------")

for order in orders:
    orderId = order[0]
    itemName = order[1]
    quantity = order[2]
    status = order[3]

    if quantity >= 10:
        orderType = "Bulk"
    elif quantity >= 5:
        orderType = "Standard"
    else:
        orderType = "Small"

    if status == "Paid":
        paidCount = paidCount + 1
    else:
        pendingCount = pendingCount + 1

    totalItems = totalItems + quantity
    print(orderId, "-", itemName, "-", quantity, "-", orderType, "-", status)

print("------------------------------------------")
print("Paid Orders:", paidCount)
print("Pending Orders:", pendingCount)
print("Total Items:", totalItems)
