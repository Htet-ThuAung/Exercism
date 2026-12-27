"""Convert a phrase to its acronym"""
def abbreviate(words):
    """
    Arguments:
        words: the input wrod phrase
    Returns:
        abbreviate word
    """
    words = words.replace("-", " ")
    words = words.replace("_", " ")
    list_of_words = words.split()


    result = [word[0].upper() for word in list_of_words]
   
    return "".join(result)