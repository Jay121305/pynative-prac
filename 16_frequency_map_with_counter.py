from collections import Counter


def character_frequency(text):
    return Counter(character.lower() for character in text if character != " ")
