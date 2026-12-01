class BakeryOrder:
    def __init__(self, orderId, itemName, quantity):
        self.orderId = orderId
        self.itemName = itemName
        self.quantity = quantity

    def getDescription(self):
        return f"{self.orderId}: {self.quantity} {self.itemName}"
