################################################################################
# 03_1_solution.py
################################################################################

import logging

log = logging.getLogger("solution")

#
#
#


class SquareChecker:
    def __init__(self, data: list):
        self.data = data

    def check_for_square(self, start_x: int, start_y: int) -> int:
        return 0

    def count_squares(self) -> int:
        result = 0

        for y in range(0, len(self.data)):
            for x in range(0, len(self.data[0])):
                log.debug("checking for square at (%d, %d)", x, y)
                result += self.check_for_square(x, y)

        return result


#
#
#


def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    result = 0

    # Load the map into an array of arrays, where each line becomes a list of
    # characters.

    data = []
    for line in input_data:
        data.append(list(line))

    # Print the current data map if debugging is enabled.

    if use_debug:
        log.debug("current data map:")
        for row in data:
            log.debug("  " + "".join(row))

    #

    checker = SquareChecker(data)
    result = checker.count_squares()

    return result


################################################################################
# END
################################################################################
