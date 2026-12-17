

items = ["Rice", "Wheat", "Sugar", "Oil",
         "Milk", "Tea", "Salt", "Biscuits"]

prices = [149.5, 142.75, 45.0, 112.75,
          130.0, 85.5, 20.0, 25.5]

qty = [2, 3, 1, 2, 5, 1, 2, 4]

gst_rate = 5

total_bill = 0
total_gst = 0

line_totals = []

print("========== KIRANA BILL ==========")
print("Item\t\tPrice\tQty\tAmount")
print("---------------------------------")

for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity
    gst = amount * gst_rate / 100

    final_amount = round(amount + gst, 2)

    line_totals.append(final_amount)

    total_bill += final_amount
    total_gst += gst

    print(item, "\t\t", price, "\t", quantity, "\t", final_amount)

total_gst = round(total_gst, 2)

print("---------------------------------")
print("Total GST: ₹", total_gst)
print("Total Bill: ₹", round(total_bill, 2))

costliest_items = []

for amount, name in zip(line_totals, items):
    costliest_items.append((amount, name))

sorted_items = sorted(costliest_items, reverse=True)

print("\n--- TOP 3 COSTLIEST ITEMS ---")

for amount, name in sorted_items[:3]:
    print(name, ":", "₹", amount)

premium_items = []

for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)

premium_items.sort()

print("\n--- PREMIUM ITEMS ---")

for item in premium_items:
    print(item)
