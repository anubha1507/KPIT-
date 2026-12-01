# E3.1: Bakery functions with parameters and default values

def calculateBill(quantity, unitPrice, discount=0):
    subtotal = quantity * unitPrice
    discountAmount = subtotal * discount / 100
    payable = subtotal - discountAmount
    return payable

print("Chocolate Cake bill:", calculateBill(3, 149.50))
print("Bulk Chocolate Cake bill:", calculateBill(12, 149.50, 10))
