"""Generating the lyric of the song 'I know an Old Lady Who Swallowed a fly'"""
def recite(start_verse, end_verse):
    """
    Arguments:
        start_verse, end_verse (int): the start and end of the verse number
    Returns:
        str: the verses
    """
    animals = [("fly", ""),
            ("spider", "It wriggled and jiggled and tickled inside her."),
            ("bird", "How absurd to swallow a bird!"),
            ("cat", "Imagine that, to swallow a cat!"),
            ("dog", "What a hog, to swallow a dog!"),
            ("goat", "Just opened her throat and swallowed a goat!"),
            ("cow", "I don't know how she swallowed a cow!"),
            ("horse", "She's dead, of course!")]

    verses = []

    for verse in range(start_verse, end_verse +1):
        index = verse - 1

        if verse > start_verse:
            verses.append("")
        
        animal = animals[index][0]
        description = animals[index][1]

        opening = f"I know an old lady who swallowed a {animal}."

        if animal == "horse":
            opening += "\n" + description
            verses.extend(opening.splitlines())
            continue

        if description:
            opening += "\n" + description   

        for i in range(index, 0, -1):
            if animals[i-1][0] == "spider":
                opening += f"\nShe swallowed the {animals[i][0]} to catch the {animals[i-1][0]} that{animals[i-1][1][2:]}"
            else:
                opening += f"\nShe swallowed the {animals[i][0]} to catch the {animals[i-1][0]}."

        opening += f"\nI don't know why she swallowed the fly. Perhaps she'll die."
        verses.extend(opening.splitlines())

    return verses