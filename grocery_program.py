def simulate_checkout():
    """
    Simulates a grocery store checkout with discounts based on veteran status.
    """
    is_veteran = input("Are you a veteran? (yes/no): ").lower()

    if is_veteran == 'yes':
        try:
            total_price = float(input("Enter the total price: "))
            discount_percentage = 0

            if total_price > 50:
                discount_percentage = 0.20  # 20% discount
            else:
                discount_percentage = 0.15  # 15% discount

            discount_amount = total_price * discount_percentage
            current_price = total_price - discount_amount

            print(f"\nOriginal Price: ${total_price:.2f}")
            print(f"Veteran Discount ({discount_percentage*100:.0f}%): -${discount_amount:.2f}")

        except ValueError:
            print("Invalid input. Please enter a valid number for the total price.")
            return # Exit if price is invalid
    elif is_veteran == 'no':
        try:
            total_price = float(input("Enter the total price: "))
            current_price = total_price
            print(f"\nOriginal Price: ${total_price:.2f}")
            print("No veteran discount applied.")
        except ValueError:
            print("Invalid input. Please enter a valid number for the total price.")
            return # Exit if price is invalid
    else:
        print("Invalid input. Please answer 'yes' or 'no' for veteran status.")
        return # Exit if veteran status is invalid

    # Seasonal discount regardless of veteran status
    seasonal_purchase = input("Have you bought any seasonal products (lemonade or popsicles)? (yes/no): ").lower()
    if seasonal_purchase == 'yes':
        seasonal_discount_percentage = 0.03 # 3% seasonal discount
        seasonal_discount_amount = current_price * seasonal_discount_percentage
        current_price -= seasonal_discount_amount
        print(f"Seasonal Product Discount ({seasonal_discount_percentage*100:.0f}%): -${seasonal_discount_amount:.2f}")

    print(f"\nFinal Price: ${current_price:.2f}")
    print("Thank you for shopping with us")

if __name__ == "__main__":
    simulate_checkout()