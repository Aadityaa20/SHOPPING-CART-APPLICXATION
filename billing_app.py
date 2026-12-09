
# Shopping Cart Billing Application

cart = {}

# 1. Add item
def add_item(name, price, quantity):
    if price <= 0 or quantity <= 0:
        print("Invalid price or quantity!")
        return

    if name in cart:
        cart[name]["quantity"] += quantity
    else:
        cart[name] = {
            "price": price,
            "quantity": quantity
        }

    print(name, "added successfully!")


# 2. Remove item
def remove_item(name):
    if name in cart:
        del cart[name]
        print(name, "removed successfully!")
    else:
        print("Item not found!")


# 3. Calculate total
def calculate_total():
    total = 0

    for item in cart.values():
        total += item["price"] * item["quantity"]

    return total


# 4. Apply discount
def apply_discount(total):
    if total > 1000:
        discount = total * 0.10
    else:
        discount = 0

    return discount


# 5. Generate bill
def generate_bill():
    print("\n========== FINAL BILL ==========")

    for name, item in cart.items():
        amount = item["price"] * item["quantity"]
        print(name, "x", item["quantity"], "=", amount)

    total = calculate_total()
    discount = apply_discount(total)
    final_amount = total - discount

    print("--------------------------------")
    print("Total Amount: Rs.", total)
    print("Discount: Rs.", discount)
    print("Final Amount: Rs.", final_amount)
    print("================================")


# Main application
def main():
    while True:
        print("\n===== SHOPPING CART =====")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. Calculate Total")
        print("4. Generate Bill")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter item name: ")
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))
            add_item(name, price, quantity)

        elif choice == "2":
            name = input("Enter item name: ")
            remove_item(name)

        elif choice == "3":
            print("Total: Rs.", calculate_total())

        elif choice == "4":
            generate_bill()

        elif choice == "5":
            print("Thank you for shopping!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
