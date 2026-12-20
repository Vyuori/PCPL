from abc import ABC, abstractmethod
from decimal import Decimal


# Порождающий паттерн: Factory Method.
class Delivery(ABC):
    @abstractmethod
    def cost(self, weight):
        pass


class Pickup(Delivery):
    def cost(self, weight):
        return Decimal("0")


class LegacyCourier:
    """Старый интерфейс: стоимость в копейках."""

    def rate_cents(self, weight):
        return 15000 + int(weight * 5000)


# Структурный паттерн: Adapter.
class CourierAdapter(Delivery):
    def __init__(self, legacy):
        self.legacy = legacy

    def cost(self, weight):
        return Decimal(self.legacy.rate_cents(weight)) / 100


class DeliveryFactory(ABC):
    @abstractmethod
    def create(self):
        pass

    def quote(self, weight):
        if weight <= 0:
            raise ValueError("Вес должен быть положительным")
        return self.create().cost(weight)


class PickupFactory(DeliveryFactory):
    def create(self):
        return Pickup()


class CourierFactory(DeliveryFactory):
    def __init__(self, legacy=None):
        self.legacy = legacy if legacy is not None else LegacyCourier()

    def create(self):
        return CourierAdapter(self.legacy)


# Поведенческий паттерн: Strategy.
class Discount(ABC):
    @abstractmethod
    def apply(self, amount):
        pass


class NoDiscount(Discount):
    def apply(self, amount):
        return amount


class StudentDiscount(Discount):
    def apply(self, amount):
        return amount * Decimal("0.90")


class Order:
    def __init__(self, price, weight, delivery, discount):
        self.price = Decimal(str(price))
        self.weight = weight
        self.delivery = delivery
        self.discount = discount

    def total(self):
        amount = self.discount.apply(self.price)
        return (amount + self.delivery.quote(self.weight)).quantize(
            Decimal("0.01"))


if __name__ == "__main__":
    for factory in (PickupFactory(), CourierFactory()):
        for strategy in (NoDiscount(), StudentDiscount()):
            order = Order(1000, 2, factory, strategy)
            print(f"{type(factory).__name__}, "
                  f"{type(strategy).__name__}: {order.total()} руб.")
