# Hands-on Practice: Bakery order processing using functions and collections

menu = ["Chocolate Cake", "Vanilla Cupcake", "Brownie"]
prices = [149.50, 99.75, 79.00]

def getUnitPrice(itemName):
    if itemName not in menu:
        return None
    itemIndex = menu.index(itemName)
    return prices[itemIndex]

def calculateBill(quantity, unitPrice, discount=0):
    subtotal = quantity * unitPrice
    discountAmount = subtotal * discount / 100
    return subtotal, discountAmount, subtotal - discountAmount

def processOrder(customerName, itemName, quantity):
    unitPrice = getUnitPrice(itemName)

    if not customerName:
        print("Invalid input: Customer name cannot be empty.")
        return
    if unitPrice is None:
        print("Invalid input: Item is not available in the menu.")
        return
    if quantity <= 0:
        print("Invalid input: Quantity must be greater than zero.")
        return

    discount = 10 if quantity >= 10 else 0
    subtotal, discountAmount, payable = calculateBill(quantity, unitPrice, discount)

    print("Customer:", customerName)
    print("Item:", itemName)
    print("Quantity:", quantity)
    print("Subtotal:", subtotal)
    print("Discount:", discountAmount)
    print("Payable:", payable)

customerName = input("Enter customer name: ").strip()
itemName = input("Enter cake or pastry name: ").strip()
quantityText = input("Enter quantity: ").strip()

try:
    quantity = int(quantityText)
except ValueError:
    print("Invalid input: Quantity must be a whole number.")
    quantity = 0

processOrder(customerName, itemName, quantity)

bulkQuantities = list(map(lambda value: value * 2, [2, 6, 10]))
validQuantities = list(filter(lambda value: value >= 10, bulkQuantities))
print("Bulk Quantities:", validQuantities)

menuPrices = {
    itemName: price
    for itemName, price in zip(menu, prices)
}
discountedPrices = {
    itemName: price - price * 10 / 100
    for itemName, price in menuPrices.items()
}

print("Menu:", menuPrices)
print("Discounted Menu:", discountedPrices)
