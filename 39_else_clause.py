import math


def safe_sqrt(value):
    try:
        number = float(value)
        result = math.sqrt(number)
    except ValueError:
        print("Invalid input. Please enter a non-negative number.")
        return None
    else:
        print(f"Square root is {result}")
        return result


if __name__ == "__main__":
    safe_sqrt(input("Enter a number: "))
