# E1.3: Bakery menu using list, tuple, set, and dictionary
menu = ["Chocolate Cake", "Vanilla Cupcake", "Brownie"]
menu.append("Cheese Puff")
menu.remove("Brownie")

print("Menu:", menu)
print("Second Item:", menu[1])

feedback = (5, 4, 5, 3)
print("Feedback:", feedback)
print("Average Feedback:", sum(feedback) / len(feedback))

ingredients = {"flour", "sugar", "butter", "flour"}
print("Ingredients:", ingredients)

orders = {
    "ORD-101": "Chocolate Cake",
    "ORD-102": "Vanilla Cupcake"
}

print("Orders:", orders)
print("First Order:", orders["ORD-101"])
