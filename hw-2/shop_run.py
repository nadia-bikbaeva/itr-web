from shop.product import DigitalProduct, HeavyProduct
from shop.cart import Cart
from shop.user import User, Admin
from shop.product import Product
from shop.review import Review

# создаём товары
laptop = DigitalProduct(1, "Ноутбук", 50000)
guitar = HeavyProduct(2, "Гитара", 15000, 4.5)
book = DigitalProduct(3, "Книга", 800)

# создаём пользователей
user = User(1, "Иван", "ivan@mail.ru")
admin = Admin(2, "Пётр", "petr@mail.ru")

# создаём корзину
cart = Cart()
cart.add(laptop)
cart.add(guitar)
cart.add(book)

print(cart)
print(f"\nДлина корзины: {len(cart)}")
print(f"Общая стоимость: {cart.total()}")
print(f"Стоимость с доставкой: {cart.total_with_delivery()}")

# полиморфизм
print("\nСтоимость доставки товаров:")
for product in (laptop, guitar, book):
    print(f"  {product}: {product.delivery_cost()} руб.")

try:
    Product(0, "test", 100)
except TypeError as e:
    print(f"Нельзя создать абстрактный товар: {e}")

