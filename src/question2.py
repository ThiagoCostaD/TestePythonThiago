class Orders:
    """Provides operations for combining and optimizing orders."""

    def combine_orders(self, requests, n_max):
        """
        Calculates the minimum number of trips needed to fulfill all requests,
        given a maximum value per trip.

        Args:
            requests (list[int]): List of monetary values
            requested by agencies.
            n_max (int): Maximum value that can be carried in a single trip.

        Returns:
            int: Minimum number of trips required to fulfill all requests.
        """
        if not requests:
            return 0
        requests.sort()
        left, right = 0, len(requests) - 1
        trips = 0
        while left <= right:
            if requests[left] + requests[right] <= n_max:
                left += 1
            right -= 1
            trips += 1
        return trips
