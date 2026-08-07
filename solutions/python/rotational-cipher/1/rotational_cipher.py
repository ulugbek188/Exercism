def rotate(text, key):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for char in text:
        if char.isupper():
            result += upper_alphabet[(upper_alphabet.index(char) + key) % 26]
        elif char.islower():
            result += alphabet[(alphabet.index(char) + key) % 26]

        else:
            result += char

    return result