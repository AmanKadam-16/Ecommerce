from pydantic import BaseModel, Field
from typing import List, Optional

class Product(BaseModel):
    name: str
    price: float = Field(..., gt=0)
    quantity: int = Field(..., ge=0)

class OrderItem(BaseModel):
    product: Product
    quantity: int

class Order(BaseModel):
    items: List[OrderItem]
    total: float
    discount_applied: Optional[str] = None
    final_price: float
    payment_method: str