"""Parse and evaluate simple math problems returning the answer as an integer"""
def answer(question):
    """
    Args:
        question(str): string to resolve the math
    Returns:
        result(int): convert the string to math operations
    """
    parse_str = question.strip("?").split()
    stop_words = ["What", "is", "by"]

    filtered_word = [word for word in parse_str if word not in stop_words]

    print(parse_str)
    print(filtered_word)

    operators = ["plus", "minus", "multiplied", "divided"]

    types = []
    
    if not filtered_word:
        raise ValueError("syntax error")
        
    for token in filtered_word:
        try:
            int(token)
            types.append("NUMBER")
        except ValueError:
            if token in operators:
                types.append("OPERATOR")
            else:
                types.append("UNKNOWN")

    if "UNKNOWN" in types:
        raise ValueError("unknown operation")
    
    if types[-1] != "NUMBER":
        raise ValueError("syntax error")
    
    for index, token_type in enumerate(types):
        if index % 2 == 0:
            if token_type != "NUMBER":
                raise ValueError("syntax error")
        else:
            if token_type != "OPERATOR":
                raise ValueError("syntax error")

    result = int(filtered_word[0])

    for index in range(1, len(filtered_word), 2):
        operator = filtered_word[index]
        number = int(filtered_word[index + 1])

        if operator == "plus":
            result += number
        elif operator == "minus":
            result -= number
        elif operator == "multiplied":
            result *= number
        elif operator == "divided":
            result //= number

    return result