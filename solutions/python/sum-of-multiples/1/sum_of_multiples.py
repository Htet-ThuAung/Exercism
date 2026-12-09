"""Calculating the energy points that get awarded to players
when they completed a level
"""
def sum_of_multiples(limit, multiples):
    """
    Parameters:
        limit(int): the level of the player completed
        multiples(list): the base value of each magical item
    Returns:
        int: the total energy point the player is awarded
    """
    all_multiples = set()
    for factor in multiples:
        if factor  == 0:
            continue
        current_multiples = set(range(factor, limit, factor))

        all_multiples.update(current_multiples)
    return sum(all_multiples)
