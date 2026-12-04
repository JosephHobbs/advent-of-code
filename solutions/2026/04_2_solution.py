################################################################################
# 04_2_solution.py
# Notes:
#  - Had an interesting conversation with Google Gemini on how to approach
#    this problem...
################################################################################

import logging
from typing import Final

log = logging.getLogger("solution")

#
#
#

class Instructor:

    CHAR_DEFAULT: Final = "r"
    CHAR_WILDCARD: Final = "?"

    def generate(self, barcode: str) -> str:
        '''
        Generate the required instructions to reproduce the provided barcode.
        '''
        return self._find_pattern(barcode)

    def _find_pattern(self, barcode: str) -> str:
        '''
        Find the shortest repeating pattern that can generate the given barcode.
        '''

        # Skip empty barcodes...
        barcode_length = len(barcode)
        if barcode_length == 0:
            return ""

        # Determine the fallback character to use for positions that are only ever '?'
        fallback = self.CHAR_DEFAULT if self.CHAR_DEFAULT is not None else self.CHAR_WILDCARD

        # Try all possible pattern sizes from 1 to the length of the barcode.

        for size in range(1, barcode_length + 1):
            pattern = [None] * size
            valid = True

            for i, char in enumerate(barcode):
                if char == self.CHAR_WILDCARD:
                    continue

                pos = i % size
                if pattern[pos] is None:
                    pattern[pos] = char
                elif pattern[pos] != char:
                    valid = False
                    break

            if valid:
                # Fill any position that was ONLY ever '?'
                return "".join(c if c is not None else fallback for c in pattern)

        return barcode

#
#
#


def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    result = 0

    # Surprise, it's one big barcode. Join all the lines together and strip
    # whitespace to get the full barcode.

    barcode = ""
    for line in input_data:
        barcode += line.strip()

    # Use our Instrcutor class to generate the instructions for each barcode. Then
    # add together all the lengths to determine the total number of required
    # instructions and return it.

    instructor = Instructor()
    instructions = instructor.generate(barcode)
    log.debug("barcode %s generated instructions: %s", barcode, instructions)
    result += len(instructions)

    return result

################################################################################
# END
################################################################################
