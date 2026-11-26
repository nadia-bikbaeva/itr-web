from __future__ import annotations

class Money:
    def __init__(self, amount: float, currency: str = "RUB"):
        self._amount = amount
        self._currency = currency
        
    def __str__(self):
        return f"{self._amount:.2f} {self._currency}"
    
    def __repr__(self) -> str:
        return f"Money(amount={self._amount}, currency='{self._currency}')"
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self._amount == other._amount and self._currency == other._currency
    
    def __add__(self, other: Money) -> Money:
        if self._currency != other._currency:
            raise ValueError("Cannot add Money with different currencies")
        return Money(self._amount + other._amount, self._currency)
    
if __name__ == "__main__":
    m1 = Money(5)
    m2 = Money(5)
    m3 = Money(7)
    m4 = Money(5, "USD")

    print(str(m1))
    print(repr(m1))
    print(m1 == m2)
    print(m1 == m3)
    print(m1 == m4)
    print(m1 == 5)

    print(m1 + m3)

    try:
        m1 + m4
    except ValueError as e:
        print(e)