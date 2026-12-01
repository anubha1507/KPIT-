from .menu import bakeryMenu

def calculateBill(itemName, quantity):
    if itemName not in bakeryMenu:
        return None
    if quantity <= 0:
        return None

    subtotal = bakeryMenu[itemName] * quantity
    discount = subtotal * 10 / 100 if quantity >= 10 else 0
    payable = subtotal - discount
    return subtotal, discount, payable
