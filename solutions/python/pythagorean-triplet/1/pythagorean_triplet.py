"""Given an input integer N, find all Pythagorean triplets for
    which a + b + c = N
"""
def triplets_with_sum(number):
    """
    Arguments:
        number(int): the number to find the triplet
    Returns:
        a, b, c (list): three value that satisfies the Pythagorean         triplets
    """
    triplets = []
    for a in range(1, number //3):
        for b in range(a+1, (number-a) // 2+1):
            c = number - a - b

            if a*a + b*b == c*c:
                triplets.append([a,b,c])
    return triplets