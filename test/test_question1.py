import pytest
from src.question1 import Contract, Contracts


def test_contract_string_representation():
    """Tests that the string representation of a
    Contract is formatted correctly."""
    c = Contract(1, 100)
    assert str(c) == "id=1, debt=100"


@pytest.fixture
def base_contracts():
    """Returns a base list of five contracts with sequential IDs and debts."""
    return [
        Contract(1, 1),
        Contract(2, 2),
        Contract(3, 3),
        Contract(4, 4),
        Contract(5, 5),
    ]


@pytest.mark.parametrize(
    "renegotiated, top_n, expected",
    [
        ([3], 3, [5, 4, 2]),
        ([], 3, [5, 4, 3]),
        ([1, 2, 3, 4, 5], 3, []),
        ([5], 1, [4]),
        ([3], 10, [5, 4, 2, 1]),
    ],
)
def test_get_top_n_open_contracts_varied(
    base_contracts, renegotiated, top_n, expected
):
    """
    Tests get_top_N_open_contracts with various combinations of renegotiated
    IDs and top_n values.

    Args:
        base_contracts (list[Contract]): Fixture providing
        the base contract list.
        renegotiated (list[int]): IDs of contracts already renegotiated.
        top_n (int): Number of top debtors to retrieve.
        expected (list[int]): Expected list of IDs in descending debt order.
    """
    result = Contracts().get_top_N_open_contracts(
        base_contracts, renegotiated, top_n
    )
    assert result == expected


def test_top_n_zero(base_contracts):
    """Tests that requesting top 0 contracts returns an empty list."""
    result = Contracts().get_top_N_open_contracts(base_contracts, [], 0)
    assert result == []
