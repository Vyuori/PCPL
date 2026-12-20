from behave import given, when, then
from equation import solve


@given("coefficients {a}, {b}, {c}")
def coefficients(context, a, b, c):
    context.coefficients = tuple(map(float, (a, b, c)))


@when("I solve the equation")
def calculate(context):
    context.d, context.roots = solve(*context.coefficients)


@then("discriminant is {value}")
def discriminant(context, value):
    assert context.d == float(value)


@then("roots are {values}")
def roots(context, values):
    expected = [float(x) for x in values.split(",")]
    assert context.roots == expected


@then("there are no roots")
def no_roots(context):
    assert context.roots == []
