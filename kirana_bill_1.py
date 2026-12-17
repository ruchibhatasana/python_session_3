
items = ["Rice", "Wheat", "Sugar", "Oil",
         "Milk", "Tea", "Salt", "Biscuits"]

prices = [49.5, 42.75, 45.0, 112.75,
          30.0, 85.5, 20.0, 25.5]

qty = [2, 3, 1, 2, 5, 1, 2, 4]

total_bill = 0

print("========== KIRANA BILL ==========")
print("Item\t\tPrice\tQty\tAmount")
print("---------------------------------")

for item, price, quantity in zip(items, prices, qty):

    amount = round(price * quantity, 2)

    print(item, "\t\t", price, "\t", quantity, "\t", amount)

    total_bill += amount

print("---------------------------------")
print("Total Bill: ₹", round(total_bill, 2))
print("=================================")
