import sys


if len(sys.argv) == 5:
    item_name = sys.argv[1]
    quantity = int(sys.argv[2])
    price_per_unit = float(sys.argv[3])
    discount = float(sys.argv[4])
else:
    print("Usage: python billing.py <item_name> <quantity> <price_per_unit> <discount>")
    print("Using default values...\n")
    item_name = "Milk"
    quantity = 2
    price_per_unit = 20.0
    discount = 2.0


total = quantity * price_per_unit
discount_amount = total * (discount / 100)
final_amount = total - discount_amount


print("\n----- Billing Receipt -----\n")
print(f"Item Name       : {item_name}")
print(f"Quantity        : {quantity}")
print(f"Price Per Unit  : ${price_per_unit}")
print(f"Total           : ${total:.2f}")
print(f"Discount ({discount}%) : -${discount_amount:.2f}")
print(f"Final Amount    : ${final_amount:.2f}")
print("\n----------------------------\n")
