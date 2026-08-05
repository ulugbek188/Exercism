def is_armstrong_number(number):
    number_str = str(number)
    power = len(number_str)

    total = 0

    for digit in number_str:
        digit = int(digit)
        total += digit ** power

    return total == number
