bakeryMenu = {
    "Chocolate Cake": 149.50,
    "Vanilla Cupcake": 99.75,
    "Brownie": 79.00
}

def showMenu():
    print("Bakery Menu:")
    for itemName, price in bakeryMenu.items():
        print(itemName, "-", price)
