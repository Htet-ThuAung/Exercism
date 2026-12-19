"""Implementing an evaluator for a very simple subset of Forth"""
class StackUnderflowError(Exception):
    """Error handling class"""
    pass

def evaluate(input_data):
    """
    Evaluating forth operations.
    Arguments:
        input_data(list): list of input string
    Returns:
        Forth operations
    """
    stack = []
    definitions = {}

    def execute(words):
        for word in words:
            word = word.upper()
            if word.lstrip("-").isdigit():
                stack.append(int(word))

            elif word in definitions:
                execute(definitions[word])

            elif word == "DUP":
                if len(stack) < 1:
                    raise StackUnderflowError("Insufficient number of items in stack")
                stack.append(stack[-1])

            elif word == "DROP":
                if len(stack) < 1:
                    raise StackUnderflowError("Insufficient number of items in stack")
                stack.pop()

            elif word == "SWAP":
                if len(stack) < 2:
                    raise StackUnderflowError("Insufficient number of items in stack")
                stack[-2], stack[-1] = stack[-1], stack[-2]

            elif word == "OVER":
                if len(stack) < 2:
                    raise StackUnderflowError("Insufficient number of items in stack")
                stack.append(stack[-2])
     
            elif word in ["+", "-", "*", "/"]:
                if len(stack) < 2:
                    raise StackUnderflowError("Insufficient number of items in stack")

                a = stack.pop()
                b = stack.pop()
                if word == "+":
                    stack.append(b + a)

                if word == "-":
                    stack.append(b - a)

                if word == "*":
                    stack.append(b * a)

                if word == "/":
                    if a == 0:
                        raise ZeroDivisionError("divide by zero")
                    stack.append(int(b / a))



            else:
                raise ValueError("undefined operation")


    for line in input_data:
        words = line.split()

        if not words:
            continue

        if words[0] == ":":
            if not words:
                continue

            name = words[1].upper()
            if name.lstrip("-").isdigit():
                raise ValueError("illegal operation")
            definition = [word.upper() for word in words[2:-1]]

            expanded = []

            for word in definition:
                if word in definitions:
                    expanded.extend(definitions[word])
                else:
                    expanded.append(word)

            definitions[name] = expanded
            continue
            
        execute(words)

    return stack
