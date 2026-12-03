"""Determines the state of tic-tac-toe game"""
def gamestate(board):
    """
    The game is played on 3 x 3 grid. Players take
    turns to place Xs and Os on the grid.
    """
    x_count, o_count = count_marks(board)
    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")
        
    if x_count > o_count +1:
        raise ValueError("Wrong turn order: X went twice")
    
    x_wins, o_wins = winning_lines(board)

    if x_wins and o_wins:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if x_wins and x_count != o_count + 1:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if o_wins and x_count != o_count:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if x_wins or o_wins:
        return "win"
    
    if x_count + o_count == 9:
        return "draw"
        
    return "ongoing"


def count_marks(board):
    """Count the number of X and O
    """
    x_count = 0
    o_count = 0
    for row in board:
        for cell in row:
            if cell == "X":
                x_count += 1
            elif cell == "O":
                o_count += 1

    return x_count, o_count


def winning_lines(board):
    """
    Determine the possible winning state
    """
    x_wins = False
    o_wins = False


    row_0 = board[0]
    row_1 = board[1]
    row_2 = board[2]

    col_0 = board[0][0] + board[1][0] + board[2][0]
    col_1 = board[0][1] + board[1][1] + board[2][1]
    col_2 = board[0][2] + board[1][2] + board[2][2]

    diag_1 = board[0][0] + board[1][1] + board[2][2]
    diag_2 = board[0][2] + board[1][1] + board[2][0]

    winning = [
        row_0, row_1, row_2,
        col_0, col_1, col_2,
        diag_1, diag_2
        ]
    
    for line in winning:
        if line == "XXX":
            x_wins = True

        if line == "OOO":
            o_wins = True

    return x_wins, o_wins