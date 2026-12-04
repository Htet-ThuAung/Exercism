"""OCR that converts image of text into machine-readable text."""
def convert(input_grid):
    """
    Argument:
        input_grid: list of image-like digit strings
    Returns:
        str: represented number of the input image-like string.
    """
    validate(input_grid)

    results = []

    # Process every OCR row
    for row_start in range(0, len(input_grid), 4):
        block = input_grid[row_start: row_start + 4]

        digits = []

        for col_start in range(0, len(block[0]), 3):

            digit = (
                block[0][col_start: col_start + 3],
                block[1][col_start: col_start + 3],
                block[2][col_start: col_start + 3],
                block[3][col_start: col_start + 3],
            )

            digits.append(recognize_digit(digit))

        results.append("".join(digits))

    return ",".join(results)


def validate(input_grid):
    """Function to validate the inputs are valid"""
    
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")

    for line in input_grid:
        if len(line) % 3 != 0:
            raise ValueError("Number of input columns is not a multiple of three")


def recognize_digit(digit):
    """Match algorithm to recognize a number"""
    digit_map = {
        (
            " _ ",
            "| |",
            "|_|",
            "   ",
        ): "0",

        (
            "   ",
            "  |",
            "  |",
            "   ",
        ):"1",

        (
            " _ ",
            " _|",
            "|_ ",
            "   ",
        ):"2",
        
        (
            " _ ",
            " _|",
            " _|",
            "   ",
        ):"3",

        (
            "   ",
            "|_|",
            "  |",
            "   ",
        ):"4",

        (
            " _ ",
            "|_ ",
            " _|",
            "   ",
        ):"5",

        (
            " _ ",
            "|_ ",
            "|_|",
            "   ",
        ):"6",

        (
            " _ ",
            "  |",
            "  |",
            "   ",
        ):"7",

        (
            " _ ",
            "|_|",
            "|_|",
            "   ",
        ):"8",

        (
            " _ ",
            "|_|",
            " _|",
            "   ",
        ):"9",

        (
            " _ ",
            "| |",
            "|_|",
            "   ",
        ):"0"
    }

    return digit_map.get(digit, "?")

    
