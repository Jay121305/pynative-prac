import math


def compare_floating_point_numbers():
    total = 0.1 + 0.2
    direct_comparison = total == 0.3
    close_comparison = math.isclose(total, 0.3)
    print(f"0.1 + 0.2 = {total}")
    print(f"Direct comparison with 0.3: {direct_comparison}")
    print(f"math.isclose comparison with 0.3: {close_comparison}")
    print("Floating-point numbers are stored approximately, so direct equality can fail.")


if __name__ == "__main__":
    compare_floating_point_numbers()
