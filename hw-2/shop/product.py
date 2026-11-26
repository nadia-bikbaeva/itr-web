from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, product_id: int, name: str, price: float):
        self._id = product_id
        self._name = name
        self.price = price

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if value <= 0:
            raise ValueError("Price must be greater than zero")
        self._price = value

    @abstractmethod
    def delivery_cost(self) -> float:
        pass

    def __repr__(self) -> str:
        return f"{self._name} ({self._price} руб.)"


class DigitalProduct(Product):
    """Цифровой товар — доставка не нужна, стоимость 0"""

    def delivery_cost(self) -> float:
        return 0


class HeavyProduct(Product):
    """Товар с доставкой по весу"""

    def __init__(self, product_id: int, name: str, price: float, weight_kg: float):
        super().__init__(product_id, name, price)
        self._weight_kg = weight_kg

    def delivery_cost(self) -> float:
        return self._weight_kg * 50
