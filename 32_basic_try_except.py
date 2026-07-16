def read_integer():
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return None
    else:
        print(number)
        return number


if __name__ == "__main__":
    read_integer()
