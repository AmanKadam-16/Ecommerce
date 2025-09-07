import json
from typing import List, Optional
from ..business_logic.models import Product

class ProductRepository:
    def __init__(self, filepath: str = 'products.json'):
        self.filepath = filepath

    def _load_products(self) -> List[Product]:
        try:
            with open(self.filepath, 'r') as f:
                products_data = json.load(f)
                return [Product(**p) for p in products_data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_products(self, products: List[Product]):
        with open(self.filepath, 'w') as f:
            json.dump([p.dict() for p in products], f, indent=4)

    def get_all(self) -> List[Product]:
        return self._load_products()

    def get_by_name(self, name: str) -> Optional[Product]:
        return next((p for p in self._load_products() if p.name == name), None)

    def add(self, product: Product):
        products = self._load_products()
        if self.get_by_name(product.name):
            raise ValueError("Product already exists.")
        products.append(product)
        self._save_products(products)

    def update(self, product_name: str, new_data: dict):
        products = self._load_products()
        product = next((p for p in products if p.name == product_name), None)
        if product:
            product_data = product.dict()
            product_data.update(new_data)
            updated_product = Product(**product_data)
            # Replace the old product with the updated one
            products = [updated_product if p.name == product_name else p for p in products]
            self._save_products(products)
        else:
            raise ValueError("Product not found.")

    def remove(self, name: str):
        products = [p for p in self._load_products() if p.name != name]
        self._save_products(products)