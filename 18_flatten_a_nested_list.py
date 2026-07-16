def flatten_nested_list(values):
    flat_list = []
    for value in values:
        if isinstance(value, list):
            flat_list.extend(flatten_nested_list(value))
        else:
            flat_list.append(value)
    return flat_list
