# Hands-on Practice: Sweet Home Bakery multi-module project

from bakery_project.menu import showMenu
from bakery_project.orders import calculateBill

print("Welcome to Sweet Home Bakery")
showMenu()

customerName = input("Enter customer name: ").strip()
itemName = input("Enter cake or pastry name: ").strip()
quantityText = input("Enter quantity: ").strip()

try:
    quantity = int(quantityText)
except ValueError:
    print("Invalid input: Quantity must be a whole number.")
    quantity = 0

bill = calculateBill(itemName, quantity)

if not customerName:
    print("Invalid input: Customer name cannot be empty.")
elif bill is None:
    print("Invalid input: Check the item name and quantity.")
else:
    subtotal, discount, payable = bill
    print("Customer:", customerName)
    print("Item:", itemName)
    print("Quantity:", quantity)
    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("Payable:", payable)
