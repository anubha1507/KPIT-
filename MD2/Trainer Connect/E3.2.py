# E3.2: Bakery function arguments - positional and keyword

def showOrder(itemName, quantity, unitPrice, customerName="Guest"):
    total = quantity * unitPrice
    print("Customer:", customerName)
    print("Item:", itemName)
    print("Quantity:", quantity)
    print("Total:", total)

showOrder("Brownie", 5, 79)
showOrder(unitPrice=99.75, quantity=2, itemName="Vanilla Cupcake", customerName="John")
