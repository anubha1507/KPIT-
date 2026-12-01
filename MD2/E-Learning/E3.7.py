# E3.7: Nested bakery functions and variable scope

def bakeryBill(quantity, unitPrice):
    taxRate = 5

    def calculateDiscount():
        if quantity >= 10:
            return quantity * unitPrice * 10 / 100
        return 0

    subtotal = quantity * unitPrice
    discount = calculateDiscount()
    tax = (subtotal - discount) * taxRate / 100
    payable = subtotal - discount + tax

    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("Tax:", tax)
    print("Payable:", payable)

bakeryBill(12, 149.50)
