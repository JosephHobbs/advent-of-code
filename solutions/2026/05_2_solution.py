################################################################################
# 05_2_solution.py
#
# Notes:
#  - Continuing this based on my previous (hard coded) lazy solution (see day 1
#    for details).
#  - Learned out BFS today, pretty cool...
################################################################################

import logging

from collections import deque

log = logging.getLogger("solution")

#
#
#

def calculate() -> set:

    # We're going to solve this using BFS (Breadth First Search).

    # Initialize our visited and queue with 0. We're doing this because the
    # first iteration is going to start at zero.

    visited = set([0])
    queue = deque([0])

    # Loop while the queue contains data (starting with just 0). Every iteration
    # of this loop, we're going to perform all possible calculations relative to
    # the current value. For each resulting value, we're going to make sure it
    # fits within our bounds (<= 9999). If we've not seen it before, we're going
    # to add it to the list of visited AND the queue to be processed. Once we
    # stop finding new values, we're done and have a record of all possible
    # values!
    
    while queue:
        current = queue.popleft()
        
        # Compute all possible button outcomes based on the current value.

        # TESTING
        # next_states = [
        #     current * 10 + 9,                      # B1: Append 9
        #     current * 9,                           # B2: Multiply by 9
        #     current // 2,                          # B3: Floor divide by 2
        #     int(str(current).replace('1', '9')),   # B4: Replace 1s with 9s
        #     int(format(current, 'o')),             # B5: Octal digits as decimal
        #     current // 10                          # B6: Drop last digit
        # ]

        # PUZZLE
        next_states = [
            int(format(current, 'o')),             # B1: Octal digits as decimal
            current * 5,                           # B2: Multiply by 5
            current // 10,                         # B3: Drop last digit
            int(str(current).replace('1', '9')),   # B4: Replace 1s with 9s
            current * 10 + 6,                      # B5: Append 6
            current * 7,                           # B6: Multiply by 7
            int(str(current).replace('0', '7')),   # B7: Replace 0s with 7s
            current // 3,                          # B8: Floor divide by 3
            current * 10 + 1,                      # B9: Append 1
        ]

        # Check each resulting outcome and see if it's (1) within bounds and
        # (2) if we've seen it or not. If in bounds and new to us, store it and
        # add it to the queue for future processing.
        
        for val in next_states:
            if val <= 9999 and val not in visited:
                visited.add(val)
                queue.append(val)
    
    return visited

#
#
#

def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    valid_results = calculate()
    log.debug("Valid Results: %s", valid_results)
    return sum(valid_results)

################################################################################
# END
################################################################################
