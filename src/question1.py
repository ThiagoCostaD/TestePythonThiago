class Contract:
    """Represents a contract with an identifier and a debt amount."""

    def __init__(self, id, debt):
        """
        Initializes a contract.

        Args:
            id (int): Unique identifier of the contract/associate.
            debt (float): Debt amount associated with the contract.
        """
        self.id = id
        self.debt = debt

    def __str__(self):
        """Returns the string representation of the contract."""
        return "id={}, debt={}".format(self.id, self.debt)


class Contracts:
    """Provides operations over collections of contracts."""

    def get_top_N_open_contracts(
        self, open_contracts, renegotiated_contracts, top_n
    ):
        """
        Returns the IDs of the top N debtors who have not yet renegotiated.

        Args:
            open_contracts (list[Contract]): List of contract objects.
            renegotiated_contracts (list[int]): IDs of associates who have
                already renegotiated.
            top_n (int): Number of IDs to return.

        Returns:
            list[int]: List of IDs sorted by highest debt in descending order.
        """
        renegotiated_set = set(renegotiated_contracts)
        open_only = [c for c in open_contracts if c.id not in renegotiated_set]
        sorted_contracts = sorted(
            open_only,
            key=lambda c: c.debt,
            reverse=True
            )
        return [c.id for c in sorted_contracts[:top_n]]
