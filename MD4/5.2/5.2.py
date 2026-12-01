#CSV File
import csv

# Bakery orders

orders = [
    ["Customer", "Item", "Quantity", "Price"],
    ["Anu", "Chocolate Cake", 2, 300],
    ["Riya", "Cupcake", 4, 50],
    ["Aman", "Brownie", 3, 80]
]

# Save orders in CSV file

file = open("orders.csv", "w", newline="")
writer = csv.writer(file)
writer.writerows(orders)
file.close()

# Read orders and calculate sales

total = 0

file = open("orders.csv", "r")
reader = csv.reader(file)

for row in reader:
    print(row)

    if row[0] != "Customer":
        total = total + int(row[2]) * int(row[3])

file.close()

print("Total Sales:", total)