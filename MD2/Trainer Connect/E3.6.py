# E3.6: Bakery list and dictionary comprehensions

quantities = [2, 12, 8, 20]

bulkQuantities = [quantity for quantity in quantities if quantity >= 10]
orderLabels = [f"Batch {number}" for number in range(1, 4)]
itemPrices = {
    "Chocolate Cake": 149.50,
    "Vanilla Cupcake": 99.75,
    "Brownie": 79
}

discountedPrices = {
    itemName: price - price * 10 / 100
    for itemName, price in itemPrices.items()
}

print("Bulk Quantities:", bulkQuantities)
print("Order Labels:", orderLabels)
print("Discounted Prices:", discountedPrices)
