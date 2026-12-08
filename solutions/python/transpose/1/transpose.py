"""Given an input text, output it transposed"""
def transpose(text):
    """
    Arguments:
        text(str): the input text to transpose
    Returns:
        str: the transposed result"""
    if not text:
        return ""
        
    rows = text.splitlines()
    max_len = max(len(row) for row in rows)

    result = []

    for col in range(max_len):
        new_row = ""
        
        for row in rows:
            if col < len(row):
                new_row += row[col]
            else:
                new_row += " "
        
        print(repr(new_row))
        result.append(new_row)


    fixed = []
    rightmost = 0

    for row in reversed(result):
        for index in range(len(row) -1, -1, -1):
            if row[index] != " ":
                last_char = index
                rightmost = max(rightmost, last_char)
                break
                
        trim_row = row[:rightmost + 1]
        fixed.append(trim_row)

    
    return "\n".join(reversed(fixed))
