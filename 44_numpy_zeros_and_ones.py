import numpy as np


def create_zero_and_one_arrays(size=5):
    zeros_array = np.zeros(size, dtype=int)
    ones_array = np.ones(size, dtype=int)
    return zeros_array, ones_array


if __name__ == "__main__":
    zeros_array, ones_array = create_zero_and_one_arrays()
    print(zeros_array)
    print(ones_array)
