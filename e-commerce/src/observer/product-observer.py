from abc import ABC, abstractmethod

# --- Observer Pattern ---
class Observer(ABC):
    @abstractmethod
    def update(self, product_name: str):
        pass

class StockNotifier(Observer):
    def update(self, product_name: str):
        print(f"ALERT: Product '{product_name}' is now out of stock!")

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer: Observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer):
        self._observers.remove(observer)

    def notify(self, product_name: str):
        for observer in self._observers:
            observer.update(product_name)