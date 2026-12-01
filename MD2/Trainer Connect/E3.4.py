# E3.4: Bakery map, filter, reduce, and sorted
from functools import reduce

quantities = [2, 12, 8, 20]

orderTypes = list(map(lambda quantity: "Bulk" if quantity >= 10 else "Small", quantities))
bulkOrders = list(filter(lambda quantity: quantity >= 10, quantities))
totalItems = reduce(lambda total, quantity: total + quantity, quantities)
sortedQuantities = sorted(quantities)

print("Order Types:", orderTypes)
print("Bulk Orders:", bulkOrders)
print("Total Items:", totalItems)
print("Sorted Quantities:", sortedQuantities)
