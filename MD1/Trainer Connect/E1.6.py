# E1.6: Bakery payment checks using conditions and operators
quantity = 6
unitPrice = 90
stock = 10
isMember = True

subtotal = quantity * unitPrice

if isMember:
    discount = subtotal * 10 / 100
else:
    discount = 0

payable = subtotal - discount
inStock = quantity <= stock
freeDelivery = payable >= 500 and isMember

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Payable Amount:", payable)
print("In Stock:", inStock)
print("Free Delivery:", freeDelivery)
