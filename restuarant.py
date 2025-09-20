# Import tkinter for GUI and ttk for improved Widgets
import tkinter as tk
from tkinter import ttk, messagebox

# Define the RestaurantOrderManagement class
class RestaurantOrderManagement:
    # Initialize the application
    def __init__(self, root):
        self.root = root  # The main window of the app
        self.root.title("Restaurant Management App")  # Set the title of the window

        # A dictionary to store the menu items and prices
        self.menu_items = {
            "Burger": 5,
            "Pizza": 8,
            "Pasta": 6,
            "Fries": 3,
            "Cola": 2
        }

        # A dictionary to store menu labels for dynamic update
        self.menu_labels = {}

        # A dictionary to store quantities entered by user
        self.menu_quantities = {}

        # Currency variable
        self.currency_var = tk.StringVar(value="USD")

        # Example exchange rate for INR
        self.exchange_rate = 80  # 1 USD = 80 INR

        # Call function to build GUI
        self.create_widgets()

    # Method to create widgets
    def create_widgets(self):
        title = tk.Label(self.root, text="Restaurant Menu", font=("Arial", 20, "bold"))
        title.pack(pady=10)

        # Currency selection
        currency_frame = tk.Frame(self.root)
        currency_frame.pack(pady=10)

        tk.Label(currency_frame, text="Select Currency:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)

        currency_dropdown = ttk.Combobox(currency_frame, textvariable=self.currency_var, values=["USD", "INR"])
        currency_dropdown.pack(side=tk.LEFT, padx=5)
        currency_dropdown.bind("<<ComboboxSelected>>", self.update_menu_prices)

        # Menu items frame
        menu_frame = tk.Frame(self.root)
        menu_frame.pack(pady=20)

        for item, price in self.menu_items.items():
            row = tk.Frame(menu_frame)
            row.pack(anchor="w")

            label = tk.Label(row, text=f"{item} (${price})", font=("Arial", 12))
            label.pack(side=tk.LEFT, padx=10)
            self.menu_labels[item] = label

            entry = tk.Entry(row, width=5)
            entry.pack(side=tk.LEFT, padx=10)
            self.menu_quantities[item] = entry

        # Order button
        order_btn = tk.Button(self.root, text="Place Order", command=self.place_order, font=("Arial", 12, "bold"))
        order_btn.pack(pady=20)

    # Method to update the menu prices based on the selected currency
    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1
        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{price}):")

    # Method to place an order
    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, entry in self.menu_quantities.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                price = self.menu_items[item] * rate
                cost = quantity * price
                total_cost += cost
                if quantity > 0:
                    order_summary += f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n"

        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showerror("Error", "Please order at least one item.")

# Main block to run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.geometry("800x600")  # Set the size of the window
    root.mainloop()  # Start the GUI loop

