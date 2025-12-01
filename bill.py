def bill_counter():
    print("\n======= Bill yjuuCounting App =======\n")

    items = []
    TAX_RATE = 0.05   # 5% tax (you can change it)

    while True:
        name = input("Item ka naam likho (ya 'done' likho finish karne ke liye): ")

        if name.lower() == "done":
            break

        try:
            quantity = int(input("Quantity likho: "))
            price = float(input("Har item ki price likho: "))
        except ValueError:
            print("❌ Galat value dali hai, dobara try karo!\n")
            continue

        total = quantity * price
        items.append((name, quantity, price, total))
        print(f"✔ {name} add hogaya — {quantity} x {price} = {total}\n")

    subtotal = sum(item[3] for item in items)
    tax = subtotal * TAX_RATE
    grand_total = subtotal + tax

    print("\n======== FINAL BILL ========")
    print("{:<15} {:<10} {:<10} {:<10}".format("Item", "Qty", "Price", "Total"))
    print("-" * 50)

    for name, qty, price, total in items:
        print("{:<15} {:<10} {:<10} {:<10}".format(name, qty, price, total))

    print("-" * 50)
    print(f"Subtotal:      {subtotal}")
    print(f"Tax (5%):      {tax}")
    print(f"Grand Total:   {grand_total}")
    print("============================\n")


bill_counter()
    print("-" * 50)
    print(f"Subtotal:      {subtotal}")
    print(f"Tax (5%):      {tax}")
    print(f"Grand Total:   {grand_total}")
    print("============================\n")


bill_counter()
