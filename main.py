class coffee:

    #initialize coffee with name and price
    def __init__(self, name, price):
        self.name = name
        self.price = price

class order:

    #initialize order with empty list 

    def __init__(self):

        self.items = []

    #add coffee to order

    def add_item(self, coffee):
        self.items.append(coffee)

        print (f"{coffee.name} added to your order.")

    #calculate total price of order

    def total(self):
        return sum(item.price for item in self.items)
        
    #show order summary

    def show_order(self):
        if not self.items:
            print("Your order is empty.")
            return

        print("\nyour order:")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - ${item.price}")

        print(f"Total: ${self.total()}")

    #handle checkout process
    def checkout(self):

        if not self.items:

            print("Your order is empty. Please add items before checking out.")

            return

        self.show_order()
    
        confirm = input("Do you want to proceed to checkout? (yes/no): ").strip().lower()

        if confirm == 'yes':
            print("order confirmed. Thank you for your purchase!")
            self.items.clear()  # Clear the order after checkout
        else:  
            print("Checkout cancelled.")
    
#display menu and handle user input
def main():
    menu = [
        coffee("Espresso", 2.50),
        coffee("Latte", 3.50),
        coffee("Cappuccino", 3.00),
        coffee("Americano", 2.00)
    ]

    current_order = order()

    #user interaction loop
    while True:
        print("--- Coffee Menu ---")
        for i, item in enumerate(menu, 1):
            print(f"{i}. {item.name} - ${item.price}")

        print("5. View Order")
        print("6. Checkout")
        print("7. Exit")

        choice = input("Choose an option: ").strip()
        if choice in ['1', '2', '3', '4']:
            current_order.add_item(menu[int(choice) - 1])

        elif choice == '5':
            current_order.show_order()

        elif choice == '6':
            current_order.checkout()

        elif choice == '7':
            print("Thank you for visiting CoffeeShoppy. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()   