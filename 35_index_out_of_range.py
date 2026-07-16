def print_item_at_index():
    values = [10, 20, 30, 40, 50]
    try:
        index = int(input("Enter an index: "))
        print(values[index])
    except ValueError:
        print("Please enter a valid integer index.")
    except IndexError:
        print("Index out of range. Please enter a valid index.")


if __name__ == "__main__":
    print_item_at_index()
