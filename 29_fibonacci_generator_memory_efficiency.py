def fibonacci(limit):
    current = 0
    next_value = 1
    while current <= limit:
        yield current
        current, next_value = next_value, current + next_value
