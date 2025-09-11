


def discount(price, percentage):
    """Apply discount to the price"""
    return price - (price * (percentage / 100))


def gst(price, gst_percent=18):
    """Apply GST to the price"""
    return price + (price * (gst_percent / 100))


def generate_invoice(cart, discount_percent=0, gst_percent=18):
    """Generate an invoice for the given cart"""
    print("\n---------- INVOICE ----------")
    total = 0
    for (k, v) in cart.items():
        print(f"\nItem: {k}")
        print(f"Original Price: {v}")

        discounted_price = discount(v, discount_percent)
        print(f"After {discount_percent}% Discount: {discounted_price}")

        final_price = gst(discounted_price, gst_percent)
        print(f"After {gst_percent}% GST: {final_price}")

        total += final_price

    print("\n-----------------------------")
    print(f"Total Amount Payable: {total}")
    print("------ Thanks for Shopping ------\n")
