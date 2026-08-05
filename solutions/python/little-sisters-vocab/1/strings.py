def add_prefix_un(word):
    return "un" + word


def make_word_groups(vocab_words):
    prefix = vocab_words[0]

    result = [prefix]

    for word in vocab_words[1:]:
        result.append(prefix + word)

    return " :: ".join(result)


def remove_suffix_ness(word):
    root = word[:-4]

    if root.endswith("i"):
        root = root[:-1] + "y"

    return root


def adjective_to_verb(sentence, index):
    words = sentence.split()

    adjective = words[index].strip(".")

    return adjective + "en"