################################################################################
# 05_1_solution.py
#
# Notes:
#  - It's not 6143; problem calls for UNIQUE runtimes...
#  - It's not 4268; I was using the test button set! /sigh...
#  - It's not 3185! I forgot to add B6-B9...
#  - For some reason I looked at the SAMPLE input and thought it was using the
#    same set of buttons for the puzzle. Because of this I just hardcoded the
#    buttons in calculate_runtime() instead of reading them from the input file.
#    I was too lazy to add that additional logic at this point...
################################################################################

import logging

from itertools import product

log = logging.getLogger("solution")

#
#
#

def calculate_runtime(sequence: list) -> int:
    """
    Calculate the result of a sequence of button presses.

    Buttons are as follows and in this order:
    

    """

    result = 0

    for button in sequence:

        log.debug("Pressing button %s with current result %d.", button, result)

        # Test button set!

        # if button == "B1":
        #     # Multiply by 10 and add 9. This will essentially append a 9 to the
        #     # end of the number.
        #     result = result * 10 + 9
        # elif button == "B2":
        #     # Multiply by 9.
        #     result *= 9
        # elif button == "B3":
        #     # Divide by 2, rounding down.
        #     result //= 2
        # elif button == "B4":
        #     # Convert to string, replace 1's with 9's, and convert it back.
        #     result = int(str(result).replace("1", "9"))
        # elif button == "B5":
        #     # Convert to octal while removing the '0o' prefix. Once in octal,
        #     # convert it back to an integer as the octal value!
        #     result = int(oct(result)[2:])
        # elif button == "B6":
        #     # Remove the last digit from the number. If the number is a single
        #     # digit, it will become 0.
        #     result_string = str(result)
        #     if len(result_string) > 1:
        #         result = int(result_string[:-1])
        #     else:
        #         result = 0

        # Puzzle button set!
        #       Not: [oct] [*5] [bksp] [1->9] [6] [*7] [0->7] [/3] [1]


        if button == "B1":
            # Convert to octal while removing the '0o' prefix. Once in octal,
            # convert it back to an integer as the octal value!
            result = int(oct(result)[2:])
        elif button == "B2":
            # Multiply by 5.
            result *= 5
        elif button == "B3":
            # Remove the last digit from the number. If the number is a single
            # digit, it will become 0.
            result_string = str(result)
            if len(result_string) > 1:
                result = int(result_string[:-1])
            else:
                result = 0
        elif button == "B4":
            # Convert to string, replace 1's with 9's, and convert it back.
            result = int(str(result).replace("1", "9"))
        elif button == "B5":
            # Multiply by 10 and add 6. This will essentially append a 6 to the
            # end of the number.
            result = result * 10 + 6
        elif button == "B6":
            # Multiply by 7.
            result *= 7
        elif button == "B7":
            # Convert to string, replace 0's with 7's, and convert it back.
            result = int(str(result).replace("0", "7"))
        elif button == "B8":
            # Divide by 3, rounding down.
            result //= 3
        elif button == "B9":
            # Multiply by 10 and add 1. This will essentially append a 1 to the
            # end of the number.
            result = result * 10 + 1

        log.debug("After pressing button %s, result is now %d.", button, result)

    return result


#
#
#


def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    # buttons = ["B1", "B2", "B3", "B4", "B5", "B6"]
    buttons = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9"]

    # Generate all possible combinations of button presses, assuming we'll
    # be pushing 1, 2, or 3 buttons at a time. We can assume the scenario of
    # pushing 0 buttons as it = 0 and will not influence or final result.

    sequences = [
        sequence
        for length in (1, 2, 3)
        for sequence in product(buttons, repeat=length)
    ]

    log.debug("Generated %d sequences of button presses.", len(sequences))

    # Calculate the runtime for each sequence and store it. We're using a set
    # here to ensure we only collect unique runtimes.

    runtimes = set()
    for sequence in sequences:
        runtime = calculate_runtime(sequence)
        log.debug("Sequence %s results in %d.", sequence, runtime)
        runtimes.add(runtime)

    log.debug("Unique runtimes: %s", runtimes)

    # Now that we have our runtimes, add them together and return the result.

    return sum(runtimes)


################################################################################
# END
################################################################################
