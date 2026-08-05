def equilateral(sides):
    side1, side2, side3 = sides

    if side1 <= 0 or side2 <= 0 or side3 <= 0:
        return False

    if side1 + side2 < side3:
        return False

    if side1 + side3 < side2:
        return False

    if side2 + side3 < side1:
        return False

    return side1 == side2 == side3


def isosceles(sides):
    side1, side2, side3 = sides

    if side1 <= 0 or side2 <= 0 or side3 <= 0:
        return False

    if side1 + side2 < side3:
        return False

    if side1 + side3 < side2:
        return False

    if side2 + side3 < side1:
        return False

    return (
        side1 == side2
        or side1 == side3
        or side2 == side3
    )


def scalene(sides):
    side1, side2, side3 = sides

    if side1 <= 0 or side2 <= 0 or side3 <= 0:
        return False

    if side1 + side2 < side3:
        return False

    if side1 + side3 < side2:
        return False

    if side2 + side3 < side1:
        return False

    return (
        side1 != side2
        and side1 != side3
        and side2 != side3
    )