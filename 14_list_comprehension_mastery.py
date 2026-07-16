def filter_and_uppercase(words):
    return [word.upper() for word in words if len(word) >= 4]
