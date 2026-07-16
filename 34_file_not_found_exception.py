def read_missing_file():
    filename = "missing_file.txt"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return None


if __name__ == "__main__":
    read_missing_file()
