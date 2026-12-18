"""Making a Chain of Dominoes"""
def can_chain(dominoes):
    """
    Arguments:
        dominoes: list of tuples
    Returns:
        The chain of the tuples
    """
    if not dominoes:
        return []

    chain = [dominoes[0]]
    used = {0}
    
    def backtrack():
        if len(dominoes) == len(used):
            return chain[-1][1] == chain[0][0]
        
        right_side = chain[-1][1]

        for index, domino in enumerate(dominoes):
            if index in used:
                continue

            if domino[0] == right_side:
                chain.append(domino)
                used.add(index)
                if backtrack():
                    return True
                chain.pop()
                used.remove(index)

            elif domino[1] == right_side:
                flipped_domino = domino[1], domino[0]
                chain.append(flipped_domino)
                used.add(index)
                if backtrack():
                    return True
                chain.pop()
                used.remove(index)
        return False

    if backtrack():
        return chain
    return None
    
