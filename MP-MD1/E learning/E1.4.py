class BakeryOrder:
    def __init__(self, orderId, itemName, quantity):
        self.orderId = orderId
        self.itemName = itemName
        self.quantity = quantity

    def orderType(self):
        if self.quantity >= 10:
            return "Bulk"
        if self.quantity >= 5:
            return "Standard"
        return "Small"

    def getDescription(self):
        return f"{self.orderId}: {self.quantity} {self.itemName} - {self.orderType()}"


order = BakeryOrder("ORD-101", "Chocolate Cake", 12)

print(order.getDescription())
