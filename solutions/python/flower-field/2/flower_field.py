"""find all the flowers in the garden using numeric hints that indicate how many flowers are directly adjacent (horizontally, vertically, diagonally) to a square"""
def annotate(garden):
    """
    given an input list of string and return the adjecent count of
    the flower
    """
    if not garden:
        return []

    expected_length = len(garden[0])
    for row in garden:
        if len(row) != expected_length:
            raise ValueError("The board is invalid with current input.")

        
    result = [list(row) for row in garden]

    for row_index, row in enumerate(garden):
        current_row = row_index

        for col_index, value in enumerate(row):

            if value not in [" ", "*"]:
                raise ValueError("The board is invalid with current input.")
            
            current_col = col_index

            flower_counter = 0

            if garden[current_row][current_col] == "*":
                continue

            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):

                    if dr == 0 and dc == 0:
                        continue
                        
                    neighbor_row = current_row + dr
                    neighbor_col = current_col + dc
                    
                    if 0 <= neighbor_row < len(garden) and \
                        0 <= neighbor_col < len(garden[0]):

                        if garden[neighbor_row][neighbor_col] == "*":
                            flower_counter += 1

            result[current_row][current_col] = str(flower_counter).replace("0"," ")
    
    result = ["".join(row) for row in result]
    return result