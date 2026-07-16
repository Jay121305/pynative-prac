def power_set(values):
    subsets = [frozenset()]
    for value in values:
        subsets += [subset | {value} for subset in subsets]
    return subsets
