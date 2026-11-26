from shop.product import Product


class Cart:
    def __init__(self):
        self._items: list[Product] = []

    def add(self, product: Product):
        if not isinstance(product, Product):
            raise TypeError("Only Product instances can be added to cart")
        self._items.append(product)

    def total(self) -> float:
        return sum(item.price for item in self._items)

    def total_with_delivery(self) -> float:
        return sum(item.price + item.delivery_cost() for item in self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        if not self._items:
            return "Корзина пуста"
        items_str = "\n".join(f"  {i+1}. {item}" for i, item in enumerate(self._items))
        return f"Корзина ({len(self._items)} товаров, {self.total()} руб.):\n{items_str}"
