from decimal import Decimal
from unittest.mock import Mock
import pytest
from patterns import (Pickup, PickupFactory, CourierFactory,
                      CourierAdapter, LegacyCourier,
                      NoDiscount, StudentDiscount, Order)


def test_factory_method_pickup():
    assert isinstance(PickupFactory().create(), Pickup)
    assert PickupFactory().quote(2) == 0


def test_factory_method_courier():
    assert isinstance(CourierFactory().create(), CourierAdapter)
    assert CourierFactory().quote(2) == Decimal("250")


def test_adapter_with_mock():
    legacy = Mock(spec=LegacyCourier)
    legacy.rate_cents.return_value = 12345
    assert CourierFactory(legacy).quote(3) == Decimal("123.45")
    legacy.rate_cents.assert_called_once_with(3)


def test_strategy():
    order = Order(1000, 2, CourierFactory(), NoDiscount())
    assert order.total() == Decimal("1250.00")
    order.discount = StudentDiscount()
    assert order.total() == Decimal("1150.00")


def test_validation():
    with pytest.raises(ValueError):
        PickupFactory().quote(0)


def test_mock_discount():
    discount = Mock()
    discount.apply.return_value = Decimal("800")
    order = Order(1000, 2, PickupFactory(), discount)
    assert order.total() == Decimal("800.00")
    discount.apply.assert_called_once_with(Decimal("1000"))
