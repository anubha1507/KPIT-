# E1.5: Bakery customer order using user input
customerName = input("Enter customer name: ")
itemName = input("Enter cake or pastry name: ")
quantity = int(input("Enter quantity: "))
unitPrice = float(input("Enter unit price: "))

total = quantity * unitPrice

print("\n--- Sweet Home Bakery Order ---")
print("Customer:", customerName)
print("Item:", itemName)
print("Quantity:", quantity)
print("Unit Price:", unitPrice)
print("Total Amount:", total)
