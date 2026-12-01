# E2.1: Bakery order quantity using if, elif, and else
orderQuantity = 12

print("Bakery Order Evaluation")
print("Quantity:", orderQuantity)

if orderQuantity >= 10:
    orderType = "Bulk"
    deliveryTime = "Next day"
elif orderQuantity >= 5:
    orderType = "Standard"
    deliveryTime = "Same day"
else:
    orderType = "Small"
    deliveryTime = "Immediate"

print("Order Type:", orderType)
print("Delivery Time:", deliveryTime)
