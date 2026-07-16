def squares_of_even_numbers(numbers):
    return list(map(lambda number: number * number, filter(lambda number: number % 2 == 0, numbers)))
