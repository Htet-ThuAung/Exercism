"""Counting how many words occurs in a subtitile of a drama"""
def count_words(sentence):
    """
    Parameters:
        sentence(str): the input subtitle string
    Return:
        dict: the words and its corresponding count
    """
    word_counts = {}
    
    separators = ",:?\t\n!&$%^.@_"
    for char in separators:
        sentence = sentence.replace(char, " ")

    lowercase_words = sentence.lower().split()
    for word in lowercase_words:
        word = word.strip("'")
        if word == "":
            continue
        if word not in word_counts:
            word_counts[word] = 1
        else:
            word_counts[word] += 1

    return word_counts