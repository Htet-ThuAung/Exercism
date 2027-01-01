from collections import Counter

"""Picking the best hand(s) from a list of poker hands"""
def best_hands(hands):
    hand_scores = []
    for hand in hands:
        cards = hand.split()
        rank = [card[:-1] for card in cards]
        suit = [card[-1] for card in cards]

        scores = {
            "J": 11,
            "Q": 12,
            "K": 13,
            "A": 14,
        }

        result = [scores[num]  if num in scores else int(num) for num in rank]

        is_flush = len(set(suit)) == 1

        sorted_rank = sorted(result)

        is_ace_low = sorted_rank == [2, 3, 4, 5, 14]

        consecutive = 0 
        for index in range(1, len(sorted_rank)):
            if sorted_rank[index] - sorted_rank[index- 1] == 1:
                consecutive += 1

        is_straight = consecutive == 4 or is_ace_low

        is_straight_flush = is_flush and is_straight
        counts = Counter(result)

        pair_ranks = sorted(
            [rank for rank, count in counts.items() if count == 2],
            reverse=True
        )

        three_ranks = [
            rank for rank, count in counts.items() if count == 3
        ]

        four_ranks = [
            rank for rank, count in counts.items() if count == 4
        ]



        is_one_pair = sorted(counts.values()) == [1, 1, 1, 2]

        is_two_pairs = sorted(counts.values()) == [1, 2, 2]

        is_full_house = sorted(counts.values()) == [2, 3]

        is_three_kind = sorted(counts.values()) == [1, 1, 3]

        is_four_kind = sorted(counts.values()) == [1, 4]

        if is_straight_flush:
            highest = 5 if is_ace_low else max(result)
            hand_score = (8, highest)
        
        elif is_four_kind:
            remaining = sorted([rank for rank in result if rank not in four_ranks], reverse=True)
            hand_score = (7,) + tuple(four_ranks) + tuple(remaining)

        elif is_full_house:
            hand_score = (6,) + tuple(three_ranks) + tuple(pair_ranks)

        elif is_flush:
            hand_score = (5,) + tuple(sorted(result, reverse=True))
        
        elif is_straight:
            straight_high = 5 if is_ace_low else max(result)
            hand_score = (4, straight_high)

        elif is_three_kind:
            remaining = sorted([rank for rank in result if rank not in three_ranks], reverse=True)
            hand_score = (3,) + tuple(three_ranks) + tuple(remaining)

        elif is_two_pairs:
            remaining = [rank for rank in result if rank not in pair_ranks]
            hand_score = (2,) +  tuple(pair_ranks) + tuple(remaining)

        elif is_one_pair:
            pair_rank = next(rank for rank, count in counts.items() if count == 2)
            remaining = sorted(
                [rank for rank in result if rank != pair_rank],
                reverse=True
            )
            hand_score = (1, pair_rank) + tuple(remaining)
        else:
            hand_score = (0,) + tuple(sorted(result, reverse=True))
        
        hand_scores.append(hand_score)

    highest_score = max(hand_scores)
    winners = []
    for hand, strength in zip(hands, hand_scores):
        if strength == highest_score:
            winners.append(hand)

    return winners
