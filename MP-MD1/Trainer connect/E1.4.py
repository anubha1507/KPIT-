quantityText = "12"
priceText = "149.50"
discountText = "10"

quantity = int(quantityText)
price = float(priceText)
discount = int(discountText)

bill = quantity * price
discountAmount = bill * discount / 100
payableAmount = bill - discountAmount

print("Quantity:", quantity, type(quantity))
print("Price:", price, type(price))
print("Discount:", discount, "%")
print("Bill:", bill)
print("Discount Amount:", discountAmount)
print("Payable Amount:", payableAmount)
