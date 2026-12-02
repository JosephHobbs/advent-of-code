################################################################################
# 02_2_solution.py
################################################################################

import logging

log = logging.getLogger("solution")

#
#
#


class WaypointCostCalculator:
    """
    Calculates the cost to move between waypoints. The waypoints are defined in
    the 'waypoints' dictionary, and movement must follow the order specified.
    If the target comes before the current, wrap around to the beginning.
    """

    waypoints = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

    @staticmethod
    def calculate(current_waypoint: str, target_waypoint: str) -> int:
        """
        Calculate the cost to move from the current waypoint to the target waypoint.

        Parameters:
        - current_waypoint (str): The current waypoint.
        - target_waypoint (str): The target waypoint.

        Returns:
        - int: The cost to move from the current waypoint to the target waypoint.
        """

        current_index = WaypointCostCalculator.waypoints[current_waypoint]
        target_index = WaypointCostCalculator.waypoints[target_waypoint]

        if target_index == current_index:
            # Same waypoint, so the cost is the length of the list.
            return len(WaypointCostCalculator.waypoints)
        elif target_index >= current_index:
            # Target comes after current, so the cost is the difference.
            return target_index - current_index
        else:
            # Target comes before current, so the cost wraps around.
            return len(WaypointCostCalculator.waypoints) - current_index + target_index


#
#
#


def refactor_input(input_data: str) -> str:
    """
    Reorder the input data according to the fixed waypoint order of "rvbgyo".
    Order so that the distance traveled is the maximum possible.
    """

    counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for char in input_data:
        counts[char] += 1

    return "".join(char * counts[char] for char in "rvbgyo")


#
#
#


def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    # We only expect one row, so grab it...
    input_data = refactor_input(input_data[0])

    # Assume the current position R and an initial cost of 0
    current_position = "r"
    total_cost = 0

    # For each one, calculate the cost to move, store it and move.
    for i in range(0, len(input_data)):

        target = input_data[i]
        cost = WaypointCostCalculator.calculate(current_position, target)
        print(f"Cost to move from {current_position} to {target} is {cost}")
        total_cost += cost
        current_position = target

    # Return the total cost!
    return str(total_cost)


################################################################################
# END
################################################################################
