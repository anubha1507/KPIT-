# E2.4: Bakery order processing using a while loop
pendingOrders = 5
completedOrders = 0

print("Bakery Order Processing")

while pendingOrders > 0:
    completedOrders = completedOrders + 1
    pendingOrders = pendingOrders - 1
    print("Completed:", completedOrders, "- Pending:", pendingOrders)

print("All bakery orders processed")
