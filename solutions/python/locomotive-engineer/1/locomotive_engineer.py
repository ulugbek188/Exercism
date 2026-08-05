"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*wagon_ids):
    return list(wagon_ids)
    
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """

def fix_list_of_wagons(each_wagons_id, missing_wagons):
    first, second, locomotive, *remaining = each_wagons_id

    return [
        locomotive,
        *missing_wagons,
        *remaining,
        first,
        second
    ]
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """


def add_missing_stops(route, **kwargs):
    route["stops"] = list(kwargs.values())
    return route
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """


def extend_route_information(route, more_route_information):
    return {
        **route,
        **more_route_information
    }
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """


def fix_wagon_depot(wagons_rows):
    red, blue, orange = wagons_rows

    r1, r2, r3 = red
    b1, b2, b3 = blue
    o1, o2, o3 = orange

    return [
        [r1, b1, o1],
        [r2, b2, o2],
        [r3, b3, o3]
    ]
    
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
