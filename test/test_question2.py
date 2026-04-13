import pytest
from src.question2 import Orders


@pytest.mark.parametrize(
    "requests, n_max, expected",
    [
        ([70, 30, 10], 100, 2),
        ([10, 20, 30, 40], 50, 2),
        ([10, 20, 30, 40, 50], 50, 3),
        ([40, 40, 40, 40], 50, 4),
        ([10, 10, 10, 10, 10], 100, 3),
        ([50], 50, 1),
        ([], 100, 0),
        ([30, 20, 10], 30, 2),
    ],
)
def test_combine_orders_scenarios(requests, n_max, expected):
    """
    Tests combine_orders with various request lists and maximum trip values.

    Args:
        requests (list[int]): Monetary values requested by agencies.
        n_max (int): Maximum value allowed per trip.
        expected (int): Expected minimum number of trips.
    """
    assert Orders().combine_orders(requests, n_max) == expected


def test_combine_orders_all_at_limit():
    """Tests that requests exactly at the limit each require their own trip."""
    requests = [100, 100, 100]
    n_max = 100
    assert Orders().combine_orders(requests, n_max) == 3
