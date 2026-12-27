"""Implementing run-length encoding and decoding."""
def decode(string):
    """
    Arguments:
        string: the encoded count string
    Returns:
        the decoded string
    """
    i = 0
    result = []

    while i < len(string):
        if not str.isdigit(string[i]):
            result.append(string[i])
            i += 1
        else:
            digits = []
            while i < len(string) and string[i].isdigit():
                digits.append(string[i])
                i += 1
            
            integers = "".join(digits)
            
            result.append(int(integers) * string[i])
            i += 1
            
    return "".join(result)


def encode(string):
    """
    Arguments:
        string: the original repeated string
    Returns:
        string: the encoded count string
    """
    if string == "":
        return ""
    
    count = 1
    result = []

    for i in range(1, len(string)):
        if string[i] == string[i - 1]:
            count += 1      
        else:
            result.append((str(count) if count > 1 else "") + string[i-1])
            count = 1

    result.append((str(count) if count > 1 else "") + string[-1])

    return "".join(result)
        