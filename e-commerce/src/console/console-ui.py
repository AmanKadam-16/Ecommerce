from ..business_logic.services import ProductService, OrderService
from ..business_logic.models import Product, OrderItem
from ..data_access.logger import logger

class ConsoleUI:
    def __init__(self, product_service: ProductService, order_service: OrderService):
        self.product_service = product_service
        self.order_service = order_service

    def run(self):
        logger.log("Application started.")
        while True:
            print("\n--- E-commerce System ---")
            print("1. Admin Menu")
            print("2. Customer Menu")
            print("3. Exit")
            choice = input("Enter choice: ")

            if choice == '1':
                self.admin_menu()
            elif choice == '2':
                self.customer_menu()
            elif choice == '3':
                logger.log("Application exited.")
                break
            else:
                print("Invalid choice. Please try again.")

    def admin_menu(self):
        while True:
            print("\n--- Admin Menu ---")
            print("1. Add Product")
            print("2. Update Product")
            print("3. Remove Product")
            print("4. View All Products")
            print("5. Back to Main Menu")
            choice = input("Enter choice: ")

            if choice == '1':
                self._add_product()
            elif choice == '2':
                self._update_product()
            elif choice == '3':
                self._remove_product()
            elif choice == '4':
                self._view_all_products()
            elif choice == '5':
                break
            else:
                print("Invalid choice.")

    def _add_product(self):
        try:
            name = input("Enter product name: ")
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))
            product = self.product_service.add_product(name, price, quantity)
            logger.log(f"Product added: {product.name}")
            print(f"Product '{product.name}' added successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def _update_product(self):
        name = input("Enter the name of the product to update: ")
        try:
            price_str = input("Enter new price (or press Enter to skip): ")
            quantity_str = input("Enter new quantity (or press Enter to skip): ")
            
            update_data = {}
            if price_str:
                update_data['price'] = float(price_str)
            if quantity_str:
                update_data['quantity'] = int(quantity_str)

            if not update_data:
                print("No updates provided.")
                return

            self.product_service.update_product(name, update_data)
            logger.log(f"Product updated: {name}")
            print("Product updated successfully.")
        except (ValueError, KeyError) as e:
            print(f"Error: {e}")

    def _remove_product(self):
        name = input("Enter product name to remove: ")
        try:
            self.product_service.remove_product(name)
            logger.log(f"Product removed: {name}")
            print(f"Product '{name}' removed.")
        except ValueError as e:
            print(f"Error: {e}")

    def _view_all_products(self):
        products = self.product_service.get_all_products()
        if not products:
            print("No products available.")
            return
        for p in products:
            print(f"- {p.name} | Price: ${p.price:.2f} | Quantity: {p.quantity}")

    def customer_menu(self):
        while True:
            print("\n--- Customer Menu ---")
            print("1. Browse Products")
            print("2. Place an Order")
            print("3. Back to Main Menu")
            choice = input("Enter choice: ")

            if choice == '1':
                self._view_all_products()
            elif choice == '2':
                self._place_order()
            elif choice == '3':
                break
            else:
                print("Invalid choice.")

    def _place_order(self):
        cart: list[OrderItem] = []
        while True:
            self._view_all_products()
            name = input("Enter product name to add to cart (or 'done' to checkout): ")
            if name.lower() == 'done':
                break
            
            product = self.product_service.get_product_by_name(name)
            if not product:
                print("Product not found.")
                continue

            try:
                quantity = int(input(f"Enter quantity for {name}: "))
                if quantity > product.quantity:
                    print(f"Not enough stock. Available: {product.quantity}")
                    continue
                cart.append(OrderItem(product=product, quantity=quantity))
                print(f"Added {quantity} of {name} to cart.")
            except ValueError:
                print("Invalid quantity.")

        if not cart:
            print("Cart is empty. Returning to menu.")
            return

        # Checkout process
        try:
            # Apply discount
            discount_type = input("Apply discount? (percentage/fixed/none): ").lower()
            discount_strategy = None
            if discount_type == "percentage":
                percent = float(input("Enter percentage: "))
                discount_strategy = ("percentage", {"percentage": percent})
            elif discount_type == "fixed":
                amount = float(input("Enter fixed amount: "))
                discount_strategy = ("fixed", {"amount": amount})

            # Choose payment method
            payment_method_choice = input("Choose payment method (credit_card/paypal): ").lower()

            # Create order
            order = self.order_service.create_order(cart, discount_strategy, payment_method_choice)
            
            # Final summary
            print("\n--- Order Summary ---")
            for item in order.items:
                print(f"- {item.product.name} (x{item.quantity})")
            print(f"Total: ${order.total:.2f}")
            if order.discount_applied:
                print(f"Discount: {order.discount_applied}")
            print(f"Final Price: ${order.final_price:.2f}")
            print(f"Payment Status: {order.payment_method}")
            logger.log(f"Order placed. Final price: {order.final_price}")

        except (ValueError, KeyError) as e:
            print(f"Order failed: {e}")