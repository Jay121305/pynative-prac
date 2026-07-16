def find_min_max(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")
    smallest = numbers[0]
    largest = numbers[0]
    for number in numbers[1:]:
        if number < smallest:
            smallest = number
        if number > largest:
            largest = number
    return smallest, largest
