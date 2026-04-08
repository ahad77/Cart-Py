class ShoppingCart:
    # Part A:
    def __init__(self, customer_name, items=None):
        self.customer_name = customer_name
        self.items = items if items is not None else []

    # Part B:
    def add_item(self, price):
        try:
            price = float(price)

            if price > 0:
                self.items.append(price)
                print(f"Added {price} to {self.customer_name}'s cart.")
            else:
                print("Error: Price must be a positive number.")

        except ValueError:
            print("Error: Invalid input. Please enter a number.")

    def remove_item(self, price):
        try:
            price = float(price)

            if price in self.items:
                self.items.remove(price)
                print(f"Removed {price} from {self.customer_name}'s cart.")
            else:
                print(f"Item with price {price} not found in the cart.")

        except ValueError:
            print("Error: Invalid input. Please enter a number.")

    def calculate_total(self):
        return sum(self.items)

    def apply_discount(self):
        total = self.calculate_total()
        if total >= 3000:
            discount = total * 0.10
            final_amount = total - discount
        else:
            final_amount = total
        return final_amount

    # Part C:
    def display_cart(self):
        total = self.calculate_total()
        final_amount = self.apply_discount()

        print("\n" + "=" * 40)
        print(f"SHOPPING CART: {self.customer_name}")
        print("-" * 40)
        print(f"Items in Cart:  {self.items}")
        print(f"Total Items:    {len(self.items)}")
        print(f"Subtotal:       {total:.2f}")
        print(f"Final Amount:   {final_amount:.2f}")
        print("=" * 40 + "\n")

    def clear_cart(self):
        self.items.clear()
        print(f"The shopping cart for {self.customer_name} has been successfully cleared.")

    def __add__(self, other):
        combined_name = f"{self.customer_name} & {other.customer_name}"
        combined_items = self.items + other.items
        return ShoppingCart(combined_name, combined_items)


#TEST SCRIPT
if __name__ == "__main__":
    ahad_cart = ShoppingCart("Ahad")
    leo_cart = ShoppingCart("Leo")

    ahad_cart.add_item(700)
    ahad_cart.add_item(1200)
    ahad_cart.add_item("-50")
    ahad_cart.add_item("abc")

    leo_cart.add_item(4000)
    leo_cart.add_item("3200")

    ahad_cart.remove_item("700")
    ahad_cart.remove_item("999")

    ahad_cart.display_cart()
    leo_cart.display_cart()

    print("ACTION: Combining Ahad & Leo's Carts")
    family_cart = ahad_cart + leo_cart
    family_cart.display_cart()

    family_cart.clear_cart()
    family_cart.display_cart()