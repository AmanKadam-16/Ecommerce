from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass

class CreditCardPayment(PaymentMethod):
    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} using Credit Card."

class PayPalPayment(PaymentMethod):
    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} using PayPal."

# --- Factory for Payments ---
def get_payment_method(method_type: str) -> PaymentMethod:
    if method_type == "credit_card":
        return CreditCardPayment()
    elif method_type == "paypal":
        return PayPalPayment()
    raise ValueError("Unknown payment method")