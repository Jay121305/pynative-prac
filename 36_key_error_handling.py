def print_capital():
    capitals = {
        "India": "New Delhi",
        "USA": "Washington, D.C.",
        "France": "Paris",
        "Japan": "Tokyo",
    }
    try:
        country = input("Enter a country name: ")
        print(capitals[country])
    except KeyError:
        print("Country not found in the dictionary.")


if __name__ == "__main__":
    print_capital()
