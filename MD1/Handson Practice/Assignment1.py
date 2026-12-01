
# Sweet Home Bakery Management

bakery = "Sweet Home Bakery"

menu = {
    "Cake": 450,
    "Cupcake": 100,
    "Brownie": 80
}

ingredients = {"Flour", "Sugar", "Butter"}
orders = [("Anubha", "Cake", 2), ("Riya", "Brownie", 3)]

print("Welcome to", bakery)
print("Menu:", menu)
print("Ingredients:", ingredients)

name = input("\nCustomer name: ").strip()
item = input("Select item: ").strip().title()
quantity = int(input("Enter quantity: "))

if name == "" or item not in menu or quantity <= 0:
    print("Invalid order details.")

else:
    price = menu[item]
    total = price * quantity

    discount = 10 if total >= 500 else 0
    final_amount = total - (total * discount / 100)

    print("\n--- Order Details ---")
    print("Customer:", name)
    print("Item:", item)
    print("Quantity:", quantity)
    print("Total:", total)
    print("Discount:", discount, "%")
    print("Final Amount:", final_amount)

    orders.append((name, item, quantity))

    print("\nAvailable Items:")
    for product, cost in menu.items():
        print(product, ":", cost)

    print("\nOrder Records:")
    for order in orders:
        print(order)

    total_items = sum(order[2] for order in orders)
    print("Total items ordered:", total_items)

pattern = r"ORD-\d{3}"
print("\nOrder code format:", pattern)
