# E3.3: Bakery calculations using lambda functions

calculateSubtotal = lambda quantity, unitPrice: quantity * unitPrice
calculateDiscount = lambda subtotal: subtotal * 10 / 100

subtotal = calculateSubtotal(8, 99.75)
discount = calculateDiscount(subtotal)

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Payable:", subtotal - discount)
