import numpy as np


def slice_first_two_rows_and_columns(array):
    return array[:2, :2]


if __name__ == "__main__":
    sample_array = np.arange(1, 17).reshape(4, 4)
    print(slice_first_two_rows_and_columns(sample_array))
