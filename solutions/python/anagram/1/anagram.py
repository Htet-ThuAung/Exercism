"""Given a target word and one or more candidate word,
find the candidates that are anagrams of the target."""
def find_anagrams(word, candidates):
    """
    Args:
        word(str): targeted word
        candidates(list): candidate list to search for targeted word
    Returns:
        result(list):
            Resulted list of anagrams
    """
    result = []
    for candidate in candidates:
        if sorted(candidate.lower()) == sorted(word.lower()) \
        and word.lower() != candidate.lower():
            result.append(candidate)

    return result
