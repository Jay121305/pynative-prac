def filter_vowel_strings(words):
    return [word for word in words if len(word) > 5 and word[0].lower() in "aeiou"]
