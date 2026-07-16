def digits_in_reverse(number):
    if number == 0:
        return [0]
    number = abs(number)
    digits = []
    while number > 0:
        digits.append(number % 10)
        number //= 10
    return digits
