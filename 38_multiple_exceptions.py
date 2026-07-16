def parse_and_divide(value, divisor):
    try:
        number = float(value)
        return number / divisor
    except ValueError:
        return "Error: value must be a number."
    except ZeroDivisionError:
        return "Error: division by zero is not allowed."
