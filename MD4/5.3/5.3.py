#JSON File
import json

# Bakery menu

menu = {
    "Chocolate Cake": 300,
    "Cupcake": 50,
    "Brownie": 80
}

# Save menu in JSON file

file = open("menu.json", "w")
json.dump(menu, file)
file.close()

# Read menu from file

file = open("menu.json", "r")
data = json.load(file)
file.close()

print("Bakery Menu:")

for item in data:
    print(item, ":", data[item])

# Add a new item

data["Chocolate Cookies"] = 120

file = open("menu.json", "w")
json.dump(data, file)
file.close()

print("New item added successfully!")