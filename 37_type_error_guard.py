def add_values(a, b):
    try:
        return a + b
    except TypeError:
        return "Error: the values cannot be added together."
