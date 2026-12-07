################################################################################
# 07_1_solution.py
#
# Notes:
################################################################################

import logging

log = logging.getLogger("solution")

#
#
#


class HatMap:

    def __init__(self):
        self._coords: dict[str, tuple[int, int]] = {}

    def get_coords(self):
        return self._coords

    def has_coord(self, label: str) -> bool:
        return label in self._coords.keys()

    def set_coord_absolute(self, label: str, x: int, y: int):
        self._coords[label] = (x, y)

    def set_coord_between(self, label: str, rl1: str, rl2: str):
        coord1 = self._coords[rl1]
        coord2 = self._coords[rl2]
        self._coords[label] = (
            (coord1[0] + coord2[0]) // 2,
            (coord1[1] + coord2[1]) // 2,
        )

    def set_coord_relative(self, label: str, target_label: str, dx: int, dy: int):
        target_coord = self._coords[target_label]
        self._coords[label] = (target_coord[0] + dx, target_coord[1] + dy)


#
#
#


def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    # Read in the input instructions and convert them into a structured format
    # we can process later.

    instructions: dict[str, tuple[str, str, str, str]] = {}
    for line in input_data:
        line_data = line.strip().split()
        if "is at" in line:
            coord_data = line_data[3].split(",")
            instructions[line_data[0]] = (
                "absolute",
                coord_data[0],
                coord_data[1],
                None,
            )
        elif "from" in line:
            coord_data = line_data[2].split(",")
            instructions[line_data[0]] = (
                "relative",
                coord_data[0],
                coord_data[1],
                line_data[4],
            )
        elif "is between" in line:
            instructions[line_data[0]] = ("between", line_data[3], line_data[5], None)

    #

    hm = HatMap()
    labels = list(instructions.keys())
    shovel_coords = None
    while not shovel_coords:
        log.debug("Remaining labels: %s", labels)
        for label in labels.copy():
            instruction = instructions[label]
            if instruction[0] == "absolute":
                hm.set_coord_absolute(label, int(instruction[1]), int(instruction[2]))
                labels.remove(label)
            elif instruction[0] == "relative":
                if hm.has_coord(instruction[3]):
                    hm.set_coord_relative(
                        label, instruction[3], int(instruction[1]), int(instruction[2])
                    )
                    labels.remove(label)
            elif instruction[0] == "between":
                if hm.has_coord(instruction[1]) and hm.has_coord(instruction[2]):
                    hm.set_coord_between(label, instruction[1], instruction[2])
                    labels.remove(label)

        if hm.has_coord("SHOVEL"):
            shovel_coords = hm.get_coords()["SHOVEL"]

    return f"{shovel_coords[0]},{shovel_coords[1]}"


################################################################################
# END
################################################################################
