quantity = int(input("Enter the quantity: "))
unit_price = 5
total_price = quantity * unit_price

if quantity > 50:
    discount_rate = 0.15
elif quantity > 30:
    discount_rate = 0.10
else:
    discount_rate = 0.0

discount_amount = total_price * discount_rate
final_price = total_price - discount_amount

print(f"Total Price (before discount): Rs {total_price:.2f}")
print(f"Discount ({int(discount_rate * 100)}%): Rs {discount_amount:.2f}")
print(f"Final Price to Pay: Rs {final_price:.2f}")
