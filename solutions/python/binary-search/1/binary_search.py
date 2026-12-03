"""A binary search algorithm finds an item in a list
by repeatedly splitting it in half."""
def find(search_list, value):
    """
    Args:
        search_list(lst): the list to search the value
        value(int): the value to search
    Returns:
        return the middle value of the array
    """
    offset = 0
    while len(search_list) >0:

        mid_index = len(search_list) // 2
        mid_value = search_list[mid_index]

        if value  == mid_value:
            return offset + mid_index

        elif value > mid_value:
            search_list = search_list[mid_index + 1:]
            offset += mid_index + 1

        else:
            search_list = search_list[:mid_index]
            
    if value not in search_list:
        raise ValueError("value not in array")
    
