"""Taking a nested array of any depth and return a fully flattened array"""
def flatten(iterable):
    """
    Arguments:
        iterable: nested list or tuple of any depth
    Returns:
        list: a flattened list
    """
    result = []
    for item in iterable:
        if item is None:
            continue
        if isinstance(item, (list, tuple)):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result