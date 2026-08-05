def get_rounds(round_number):
    return [
        round_number,
        round_number + 1,
        round_number + 2,
    ]


def concatenate_rounds(rounds_1, rounds_2):
    return rounds_1 + rounds_2


def list_contains_round(rounds, round_number):
    return round_number in rounds


def card_average(hand):
    return sum(hand) / len(hand)


def approx_average_is_average(hand):
    actual_average = sum(hand) / len(hand)
    first_last_average = (hand[0] + hand[-1]) / 2
    median = hand[len(hand) // 2]

    return (
        first_last_average == actual_average
        or median == actual_average
    )


def average_even_is_average_odd(hand):
    even_average = sum(hand[::2]) / len(hand[::2])
    odd_average = sum(hand[1::2]) / len(hand[1::2])

    return even_average == odd_average


def maybe_double_last(hand):
    if hand[-1] == 11:
        hand[-1] *= 2

    return hand