"""Returns the lyrics of the song" 'The Twelve Days of Christmas.'
"""
def recite(start_verse, end_verse):
    """
    Arguments:
        start_verse(int): The start of the verse string
        end_verse(int): The end of the verse string
    Returns:
        the start to end of the lyric
    """
    
    days = [
        "first",
        "second",
        "third",
        "fourth",
        "fifth",
        "sixth",
        "seventh",
        "eighth",
        "ninth",
        "tenth",
        "eleventh",
        "twelfth"
    ]
    
    gifts = [
        "a Partridge in a Pear Tree.",
        "two Turtle Doves",
        "three French Hens",
        "four Calling Birds",
        "five Gold Rings",
        "six Geese-a-Laying",
        "seven Swans-a-Swimming",
        "eight Maids-a-Milking",
        "nine Ladies Dancing",
        "ten Lords-a-Leaping",
        "eleven Pipers Piping",
        "twelve Drummers Drumming"
    ]

    verses = []

    for verse_num in range(start_verse, end_verse + 1):

        # Build gifts
        parts = []

        for i in range(verse_num -1, -1, -1):
            parts.append(gifts[i])

        if verse_num > 1:
            parts[-1] = "and " + parts[-1]

        # Built verse
        opening = f"On the {days[verse_num - 1]} day of Christmas my true love gave to me: "

        gift_text = ", ".join(parts)

        verse = opening + gift_text
        
        verses.append(verse)

    return verses