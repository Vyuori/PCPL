from decimal import Decimal
from behave import given, when, then
from patterns import (PickupFactory, CourierFactory, Order,
                      NoDiscount, StudentDiscount)


@given("a book order of {price} rubles and weight {weight}")
def order(context, price, weight):
    context.price = Decimal(price)
    context.weight = int(weight)


@given("delivery is {method}")
def delivery(context, method):
    factories = {"pickup": PickupFactory, "courier": CourierFactory}
    context.delivery = factories[method]()


@given("discount is {kind}")
def discount(context, kind):
    strategies = {"none": NoDiscount, "student": StudentDiscount}
    context.discount = strategies[kind]()


@when("I calculate the total")
def calculate(context):
    context.total = Order(context.price, context.weight,
                          context.delivery, context.discount).total()


@then("the total is {amount} rubles")
def total(context, amount):
    assert context.total == Decimal(amount)
