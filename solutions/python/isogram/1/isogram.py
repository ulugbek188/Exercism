def is_isogram(phrase):
    phrase = phrase.lower()
    seen = set()
    for letter in phrase:
        if letter == "-" or letter == " ":
            continue

        if letter in seen:
            return False

        seen.add(letter)

    return True