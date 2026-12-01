# E3.5: Bakery iteration using zip, enumerate, and a generator

menu = ["Chocolate Cake", "Vanilla Cupcake", "Brownie"]
prices = [149.50, 99.75, 79]

def menuGenerator():
    for itemName in menu:
        yield itemName

print("Menu with Prices:")
for index, (itemName, price) in enumerate(zip(menu, prices), start=1):
    print(index, itemName, price)

print("Generator Items:")
for itemName in menuGenerator():
    print(itemName)
