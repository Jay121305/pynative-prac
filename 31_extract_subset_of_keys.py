def extract_subset_of_keys(data, keys):
    subset = {}
    for key in keys:
        if key in data:
            subset[key] = data[key]
    return subset
