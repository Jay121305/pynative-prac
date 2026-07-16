def set_relation(first_list, second_list):
    first_set = set(first_list)
    second_set = set(second_list)
    if first_set.issubset(second_set):
        return "Subset"
    if first_set.issuperset(second_set):
        return "Superset"
    if first_set.isdisjoint(second_set):
        return "Disjoint"
    return "Neither"
