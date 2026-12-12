"""
Reciting the nursery rhyme 'This is the house that Jack Built.'
"""
def recite(start_verse, end_verse):
    """
    Return from the start verse to the end verse
    """
    result = []
    
    for verse in range(start_verse, end_verse + 1):
        result.append("This is " + build(verse - 1))
    return result

parts = [
    ("house that Jack built.", ""),
    ("malt", "that lay in"),
    ("rat","that ate"),
    ("cat", "that killed"),
    ("dog","that worried"),
    ("cow with the crumpled horn","that tossed"),
    ("maiden all forlorn", "that milked"),
    ("man all tattered and torn", "that kissed"),
    ("priest all shaven and shorn", "that married"),
    ("rooster that crowed in the morn","that woke"),
    ("farmer sowing his corn", "that kept"),
    ("horse and the hound and the horn", "that belonged to"),
]


def build(n):
    """
    Return the verse followed by the previous verse
    """
    if n == 0:
        return "the house that Jack built."
    else:
        return (
            "the " + parts[n][0] +
            " " + 
            parts[n][1] + 
            " " +
            build(n -1)
        )
