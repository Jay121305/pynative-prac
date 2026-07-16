import numpy as np


def elementwise_operations(first_array, second_array):
    addition = first_array + second_array
    multiplication = first_array * second_array
    return addition, multiplication


if __name__ == "__main__":
    first_array = np.array([1, 2, 3])
    second_array = np.array([4, 5, 6])
    addition, multiplication = elementwise_operations(first_array, second_array)
    print(addition)
    print(multiplication)
