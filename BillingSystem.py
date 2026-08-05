class BillingSystem:
    def __init__(self, tax_rate=0.08):
        """
        Initializes the billing system with a specific tax rate (default is 8%).
        """
        self.tax_rate = tax_rate
        self.cart = []

    def add_item(self, name, price, qty):
        """
        Adds a new item to the customer's cart.
        """
        if price < 0 or qty <= 0:
            print("❌ Error: Invalid price or quantity.")
            return False
            
        item_total = price * qty
        self.cart.append({
            "name": name,
            "price": price,
            "qty": qty,
            "total": item_total
        })
        print(f"✅ Added {qty}x '{name}' to cart.")
        return True

    def calculate_totals(self):
        """
        Calculates the subtotal, tax amount, and final grand total.
        """
        subtotal = sum(item["total"] for item in self.cart)
        tax_amount = subtotal * self.tax_rate
        grand_total = subtotal + tax_amount
        return subtotal, tax_amount, grand_total

    def print_receipt(self):
        """
        Prints a professionally formatted receipt to the terminal.
        """
        if not self.cart:
            print("\n🛒 Cart is empty. Cannot generate receipt.")
            return

        subtotal, tax_amount, grand_total = self.calculate_totals()

        print("\n" + "="*45)
        print(f"{'OFFICIAL RECEIPT':^45}")
        print("="*45)
        print(f"{'Item Name':<18}{'Qty':<6}{'Unit ($)':<11}{'Total ($)':<10}")
        print("-"*45)
        
        for item in self.cart:
            print(f"{item['name']:<18}{item['qty']:<6}{item['price']:<11.2f}{item['total']:<10.2f}")
            
        print("-"*45)
        print(f"{'Subtotal:':<35}${subtotal:.2f}")
        print(f"{f'Tax ({self.tax_rate*100:.0f}%):':<35}${tax_amount:.2f}")
        print("-" * 45)
        print(f"{'Grand Total:':<35}${grand_total:.2f}")
        print("="*45)
        print(f"{'Thank you for your business!':^45}")
        print("="*45)

# Main Execution Loop
if __name__ == "__main__":
    # Create an instance of the billing system with 8% sales tax
    system = BillingSystem(tax_rate=0.08)
    
    print("=== STORE BILLING SYSTEM INITIATED ===")
    
    while True:
        name = input("\nEnter item name (or type 'done' to print bill): ").strip()
        if name.lower() == 'done':
            break
            
        try:
            price = float(input(f"Enter price for '{name}': $"))
            qty = int(input(f"Enter quantity for '{name}': "))
            
            system.add_item(name, price, qty)
        except ValueError:
            print("❌ Error: Please enter valid numbers for price and quantity.")

    # Generate the bill
    system.print_receipt()
#version3
print("MYTHILY 24MIS0303 AGILE")