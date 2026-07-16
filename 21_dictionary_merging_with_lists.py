def merge_dictionaries_with_lists(first_dictionary, second_dictionary):
    merged = dict(first_dictionary)
    for key, value in second_dictionary.items():
        if key in merged:
            merged[key] = [merged[key], value]
        else:
            merged[key] = value
    return merged
