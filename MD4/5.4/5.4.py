#Failure File
import json

# Check missing file

try:
    file = open("missing.txt", "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File not found!")

# Check wrong JSON data

file = open("wrong.json", "w")
file.write("{wrong data}")
file.close()

try:
    file = open("wrong.json", "r")
    data = json.load(file)
    file.close()
except json.JSONDecodeError:
    print("Wrong JSON data!")

# Check missing bakery item

menu = {
    "Cake": 300,
    "Brownie": 80
}

try:
    print(menu["Pizza"])
except KeyError:
    print("Item not found in menu!")