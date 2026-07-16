def rotate_list(lst, n, direction):
    if not lst:
        return []
    n %= len(lst)
    if direction == "left":
        return lst[n:] + lst[:n]
    return lst[-n:] + lst[:-n]
