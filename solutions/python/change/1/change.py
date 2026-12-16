"""Determing the fewest amount of coins to give a customer for the change"""
def find_fewest_coins(coins, target):
    """
    Arguments:
        coins (list): the list of available coins
        target(int): the amount of change
    Returns:
        list: the minimum number of coins for the change
    """
    if target < 0:
        raise ValueError("target can't be negative")

    best = [None] * (target + 1)
    best[0] = []

    for amount in range(1, target + 1):
        for coin in coins:
            if amount >= coin:
                remaining = amount - coin

                if best[remaining] is not None:
                    candidate = best[remaining] + [coin]
                    candidate = sorted(candidate)

                    if best[amount] is None:
                        best[amount] = candidate
                    else:
                        if len(candidate) < len(best[amount]):
                            best[amount] = candidate
            
    if best[target] is None:
        raise ValueError("can't make target with given coins")
    return best[target]
    