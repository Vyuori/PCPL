from unittest.mock import Mock
import pytest
from equation import solve, main, read_number


def test_four_roots():
    assert solve(1, -5, 4) == (9, [-2, -1, 1, 2])


def test_zero_discriminant():
    assert solve(1, -2, 1) == (0, [-1, 1])


def test_negative_discriminant():
    assert solve(1, 0, 1) == (-4, [])


def test_degenerate_equation():
    assert solve(0, 2, -8) == (None, [-2, 2])


def test_nonfinite():
    with pytest.raises(ValueError):
        solve(float("nan"), 1, 1)


def test_mock_input_retry():
    reader = Mock(side_effect=["wrong", "nan", "5"])
    writer = Mock()
    assert read_number("A", reader, writer) == 5
    assert reader.call_count == 3
    assert writer.call_count == 2


def test_mock_main():
    reader = Mock(side_effect=["1", "-5", "4"])
    writer = Mock()
    main(reader, writer)
    writer.assert_called_once_with("D = 9.0, корни: [-2.0, -1.0, 1.0, 2.0]")
