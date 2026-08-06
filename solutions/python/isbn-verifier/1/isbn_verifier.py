def is_valid(isbn):
    isbn = isbn.replace("-", "")

    if len(isbn) != 10:
        return False

    total = 0

    for i in range(10):
        char = isbn[i]
        if char.isdigit():
            value = int(char)
        elif char == "X" and i == 9:
            value = 10
        else:
            return False

        weight = 10 - i
        total += value * weight

    return total % 11 == 0