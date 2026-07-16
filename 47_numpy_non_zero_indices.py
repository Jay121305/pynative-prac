import numpy as np


def non_zero_indices(array):
    return np.nonzero(array)


if __name__ == "__main__":
    sample_array = np.array([0, 1, 0, 3, 4, 0])
    print(non_zero_indices(sample_array))
