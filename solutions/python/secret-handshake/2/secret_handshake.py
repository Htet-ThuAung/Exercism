"""A person says a number between 1 and 31 to a sequence of actions in the secrect handshake."""
def commands(binary_str):
    """
    The function is to return respective action which represent 1

    Args:
        binary_str(str): binary digit string

    Returns:
        str: their respectvie action
    """
    actions = [
        "wink",
        "double blink",
        "close your eyes",
        "jump"
    ]
    result = []

    for bit, action in zip(reversed(binary_str), actions):
        if bit == "1":
            result.append(action)

    if binary_str[0] == "1":
        result.reverse()
    return result
