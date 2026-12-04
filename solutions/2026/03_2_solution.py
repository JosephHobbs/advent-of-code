################################################################################
# 03_2_solution.py
# Notes:
#  - Had an interesting conversation with Google Gemini on how to approach
#    this problem...
################################################################################

import logging

from itertools import combinations

log = logging.getLogger("solution")

#
#
#


def find_squares(grid: list[str]) -> set[frozenset[tuple[int, int]]]:
    '''
    Find all squares in the provided grid and return the set of unique squares
    found.
    '''

    # Generate a set containing the location of all '#' characters within
    # our map.

    hashes = set()
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == "#":
                hashes.add((row, col))

    # Use combinations() to find all unique pairs of coordinates in the set. For
    # each pair, calculate the vector between them, rotate it 90 degrees, and
    # check if the other two corners of the square exist in the set. If they do,
    # we found a square!  Add it to the total count.

    squares = set()

    for c1, c2 in combinations(hashes, 2):

        # Unpack the coordinates of the two corners.
        c1_row, c1_col = c1
        c2_row, c2_col = c2

        # Calculate the distance (vector) between the two coordinates.
        v_horiz = c2_row - c1_row
        v_vert = c2_col - c1_col

        # Use the current coordinates and vectors to calculate where the other
        # two corners would be if this were a square.
        c3 = (c2_row - v_vert, c2_col + v_horiz)
        c4 = (c1_row - v_vert, c1_col + v_horiz)

        # If the other two coordinates are present in the hash, it means they
        # are also '#' characters and we have found a square!
        if c3 in hashes and c4 in hashes:

            # Use frozenset() to deduplicate squares found in different
            # orientations. This works because frozenset() is unordered, so
            # the same four coordinates will always produce the same frozenset.
            squares.add(frozenset((c1, c2, c3, c4)))

    return squares

#
#
#


def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    result = 0

    # Find all squares in the provided input data and then return the count!

    squares = find_squares(input_data)
    result = len(squares)

    return result


################################################################################
# END
################################################################################
