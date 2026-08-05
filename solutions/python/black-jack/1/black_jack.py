def value_of_card(card):
    if card == "A":
        return 1
    elif card == "J" or card == "Q" or card == "K":
        return 10
    else:
        return int(card)


def higher_card(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)

    if value_one > value_two:
        return card_one
    elif value_two > value_one:
        return card_two
    else:
        return card_one, card_two


def value_of_ace(card_one, card_two):
    # Agar qo'lda allaqachon Ace bo'lsa, yangi Ace = 1
    if card_one == "A" or card_two == "A":
        return 1

    total = value_of_card(card_one) + value_of_card(card_two)

    if total + 11 <= 21:
        return 11
    else:
        return 1


def is_blackjack(card_one, card_two):
    ten_cards = ("10", "J", "Q", "K")

    return (
        (card_one == "A" and card_two in ten_cards)
        or
        (card_two == "A" and card_one in ten_cards)
    )


def can_split_pairs(card_one, card_two):
    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    total = value_of_card(card_one) + value_of_card(card_two)

    return 9 <= total <= 11