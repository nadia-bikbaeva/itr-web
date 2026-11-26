from shop.user import User
from shop.product import Product


class Review:
    def __init__(self, user: User, product: Product, rating: int, text: str):
        self._user = user
        self._product = product
        self.rating = rating
        self._text = text

    @property
    def rating(self) -> int:
        return self._rating

    @rating.setter
    def rating(self, value: int):
        if not (1 <= value <= 5):
            raise ValueError("Rating must be between 1 and 5")
        self._rating = value

    def is_positive(self) -> bool:
        return self._rating >= 4

    def __str__(self) -> str:
        return f"Оценка {self._rating}: {self._user} — {self._text}"
