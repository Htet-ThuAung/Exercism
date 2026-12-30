# Score categories.
# Change the values as you see fit.
YACHT = "YACHT"
ONES = "ONES"
TWOS = "TWOS"
THREES = "THREES"
FOURS = "FOURS"
FIVES = "FIVES"
SIXES = "SIXES"
FULL_HOUSE = "FULL_HOUSE"
FOUR_OF_A_KIND = "FOUR_OF_A_KIND"
LITTLE_STRAIGHT = "LITTLE_STRAIGHT"
BIG_STRAIGHT = "BIG_STRAIGHT"
CHOICE = "CHOICE"

def score(dice, category):
    """
    Arguments:
        dice(list): the 6 dice values
        category: the desired category
    Returns:
        the ruled values
    """
    categories = {
        "ONES": 1,
        "TWOS": 2,
        "THREES": 3,
        "FOURS" : 4,
        "FIVES" : 5,
        "SIXES" : 6
    }

    if category == CHOICE:
        Scores = sum(dice)
        return Scores

    if category == YACHT:
        unique_dice = set(dice)
        if len(unique_dice) == 1:
            return 50
        else:
            return 0

    counts = {}
    for num in dice:
        counts[num] = counts.get(num, 0) + 1

    if category == FULL_HOUSE:
        if 3 in counts.values() and 2 in counts.values():
            return sum(dice)
        return 0
    
    if category == FOUR_OF_A_KIND:
        for num, num_counts in counts.items():
            if num_counts >= 4:
                return num * 4
        return 0

    if category == LITTLE_STRAIGHT:
        if set(dice) == {1, 2, 3, 4, 5}:
            return 30
        return 0

    if category == BIG_STRAIGHT:
        if set(dice) == {2, 3, 4, 5, 6}:
            return 30
        return 0

    return dice.count(categories[category]) * categories[category]
