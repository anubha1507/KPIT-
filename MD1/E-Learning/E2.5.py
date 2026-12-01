# E2.5: Bakery order status using match/case
orderStatus = "Baking"

print("Bakery Order Status:", orderStatus)

match orderStatus:
    case "Received":
        message = "Start preparing the order"
    case "Baking":
        message = "Put the items in the oven"
    case "Ready":
        message = "Pack and deliver the order"
    case "Delivered":
        message = "Close the order"
    case _:
        message = "Unknown order status"

print("Next Action:", message)
