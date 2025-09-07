from .data_access.product_repository import ProductRepository
from .business_logic.services import ProductService, OrderService, StockNotifier
from .presentation.console_ui import ConsoleUI

def main():
    # Setup
    repository = ProductRepository()
    notifier = StockNotifier()
    
    product_service = ProductService(repository)
    product_service.attach(notifier)  # Attach observer for stock alerts
    
    order_service = OrderService(product_service)

    # Run UI
    ui = ConsoleUI(product_service, order_service)
    ui.run()

if __name__ == "__main__":
    main()