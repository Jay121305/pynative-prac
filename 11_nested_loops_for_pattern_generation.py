def print_number_pattern(limit=5):
    for number in range(1, limit + 1):
        for _ in range(number):
            print(number, end=" ")
        print()
