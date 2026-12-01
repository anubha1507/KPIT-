def applyDiscount(price, discountPercent):
    return price - price * discountPercent / 100


discountedPrice = applyDiscount(149.50, 10)

print("Discounted Price:", discountedPrice)
