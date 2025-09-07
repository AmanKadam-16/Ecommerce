from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def apply_discount(self, total: float) -> float:
        pass

class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage: float):
        self.percentage = percentage

    def apply_discount(self, total: float) -> float:
        return total * (1 - self.percentage / 100)

class FixedAmountDiscount(DiscountStrategy):
    def __init__(self, amount: float):
        self.amount = amount

    def apply_discount(self, total: float) -> float:
        return max(0, total - self.amount)

# --- Factory for Discounts ---
def get_discount_strategy(discount_type: str, **kwargs) -> DiscountStrategy:
    if discount_type == "percentage":
        return PercentageDiscount(**kwargs)
    elif discount_type == "fixed":
        return FixedAmountDiscount(**kwargs)
    raise ValueError("Unknown discount type")