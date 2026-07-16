def print_previous_and_current_sum():
    previous_number = 0
    for current_number in range(10):
        print(f"Current Number {current_number} Previous Number {previous_number} Sum: {current_number + previous_number}")
        previous_number = current_number
