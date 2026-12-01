#Text File
# Writing bakery details

file = open("bakery.txt", "w")
file.write("Welcome to Sweet Home Bakery\n")
file.write("We sell cakes, cupcakes and brownies.\n")
file.close()

# Reading bakery details

file = open("bakery.txt", "r")
print(file.read())
file.close()

# Adding a new item

file = open("bakery.txt", "a")
file.write("We also sell chocolate cookies.\n")
file.close()

print("File saved successfully!")