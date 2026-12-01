# E3.8: Named and lambda functions for bakery discounts

def namedDiscount(subtotal):
    return subtotal * 10 / 100

lambdaDiscount = lambda subtotal: subtotal * 10 / 100

subtotal = 1794

print("Named Function Discount:", namedDiscount(subtotal))
print("Lambda Function Discount:", lambdaDiscount(subtotal))
