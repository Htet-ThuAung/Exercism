"""Implementing basic list operations"""
def append(list1, list2):
    """
    Appending items of one list to another
    """
    result = list1.copy()
    for num in list2:
        result.append(num)
    return result

def concat(lists):
    """Concatenating two list"""
    return [item for sublist in lists for item in sublist]


def filter(function, list):
    """Filtering items from a list"""
    result = []
    for item in list:
        if function(item):
            result.append(item)
    return result


def length(list):
    """Calculating the length of a list"""
    count = 0
    for item in list:
        count += 1
    return count


def map(function, list):
    """Applying function to a list"""
    result = []
    for item in list:
        result.append(function(item))
    return result

    
def foldl(function, list, initial):
    """Accumulating result from left to right"""
    accumulator = initial
    for item in list:
        accumulator = function(accumulator, item)
    return accumulator


def foldr(function, list, initial):
    """Accumulating result from right to left"""
    accumulator = initial
    for item in list[::-1]:
        accumulator = function(accumulator, item)
    return accumulator


def reverse(list):
    """Reverse the list"""
    return list[::-1]
