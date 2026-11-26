from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass

    def describe(self) -> str:
        return f"Способ оплаты: {self.__class__.__name__}"


class CardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self._card_number = card_number

    def pay(self, amount: float) -> str:
        return f"Оплачено {amount} руб. картой {self._card_number[-4:]}"


class CashPayment(PaymentMethod):
    def __init__(self, change: float = 0):
        self._change = change

    def pay(self, amount: float) -> str:
        return f"Оплачено {amount} руб. наличными. Сдача: {self._change} руб."


if __name__ == "__main__":
    card = CardPayment("1234567890123456")
    cash = CashPayment(10.5)

    for method in (card, cash):
        print(method.describe())
        print(method.pay(100))
