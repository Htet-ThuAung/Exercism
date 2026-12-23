"""Calculating the price of any conceivable shopping basket, giving as big a disocunt as possible.
"""
from itertools import combinations

def total(basket):
    """
    Returning the possile cheapest discount
    Arguments:
        basket(list): the list of the book
    Returns:
        int: the cheapest total discount
    """
    discounts = {1: 0, 2: 0.05, 3: 0.10, 4: 0.20, 5: 0.25}

    memo = {}

    def cheapest(basket):
        """Calculating the possible discount combinations and calculate the cheapest
        """
        if not basket:
            return 0

        key = tuple(sorted(basket))

        if key in memo:
            return memo[key]
                
        available = sorted(set(basket))

        groups = []

        prices = []

        for size in range(1, len(available) + 1):
            groups.extend(combinations(available, size))

        for group in groups:

            remaining = basket.copy()
            
            for book in group:
                remaining.remove(book)

            group_price = len(group) * 800 * (1 - discounts[len(group)])

            remaining_price = cheapest(remaining)

            total_price = group_price + remaining_price

            prices.append(total_price)

        memo[key] = min(prices)

        return memo[key]
    
    return cheapest(basket)

