################################################################################
# 01_1_solution.py
################################################################################

import logging

log = logging.getLogger('solution')

#
#
#

def solve(input_filename: str, input_data: list, use_debug: bool) -> str:

    # loop through the input data and count the number of items in each container...

    containers = {}
    for container_id in input_data:
        if container_id not in containers:
            containers[container_id] = 0

        containers[container_id] += 1

    # resort containers based on the number of items in each, decending...
    sorted_containers = dict(sorted(containers.items(), key=lambda item: item[1], reverse=True))

    # if debug, give us a breakdown of the containers and their counts...
    if use_debug:
        for container_id, count in sorted_containers.items():
            log.debug(f'Container {container_id} has {count} items')

    # multiply the top 3 container ids together and return the result...
    result = 1
    for id in list(sorted_containers.keys())[:3]:
        result *= int(id)

    return str(result)

################################################################################
# END
################################################################################
