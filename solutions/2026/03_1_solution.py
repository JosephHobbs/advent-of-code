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
        self._data = data
        self._map_width = len(data[0])
        self._map_height = len(data)

    def check_for_squares(self, start_x: int, start_y: int) -> int:
        '''
        Check for squares starting at the given x and y coordinates.
        '''

        result = 0

        # Handle edge cases

        if start_x == (self._map_width - 1) or start_y == (self._map_height - 1):
            log.debug("(%d, %d) starts at a max edge, ignoring", start_x, start_y)
            return 0

        # We start by looking for a second corner to our right. If we find one,
        # we then check for the third and fourth corners based on the distance
        # between the first two corners. If all the expected locations are #, we
        # have a square and need to include it in our result.

        for x in range(start_x + 1, self._map_width):
            if self._data[start_y][x] == "#":
                log.debug("found possible 2nd corner at (%d, %d)", x, start_y)

                # Calculate the size of the square based on the first two
                # corners.  The size is the distance between the two x values.
                square_size = x - start_x

                # Check for othe other two corners. If they are there, the
                # square is valid and we can count it!

                if self.is_in_range(start_x, start_y + square_size) and self._data[start_y + square_size][start_x] == "#":
                    log.debug("found possible 3rd corner at (%d, %d)", start_x, start_y + square_size)

                    if self.is_in_range(x, start_y + square_size) and self._data[start_y + square_size][x] == "#":
                        log.debug("found possible 4th corner at (%d, %d)", x, start_y + square_size)
                        log.debug("found a valid square starting at (%d, %d) with size %d", start_x, start_y, square_size)
                        result += 1

        return result

    def count_squares(self) -> int:
        '''
        Count and return the number of squares present in the map.  A square is defined
        as four corners that are all marked with a "#".  Because it's a square, all four
        sides should be the same length.
        '''
        
        result = 0

        # Go coordinate by coordinate, looking for a #. This will be the top left
        # corner of the potential square. Then call check_for_squares() to work from
        # that starting portion of the map looking for squares. A count of the number
        # of valid squares will be returned. Tally them up and return the total.

        for y in range(0, self._map_height):
            for x in range(0, self._map_width):
                if self._data[y][x] == "#":
                    log.debug("checking for squares starting at (%d, %d)", x, y)
                    result += self.check_for_squares(x, y)

        return result

    def is_in_range(self, x: int, y: int) -> bool:
        '''
        Check if the given x and y coordinates are within the map.
        '''

        if x < 0 or x >= self._map_width:
            return False
        if y < 0 or y >= self._map_height:
            return False

        return True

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
