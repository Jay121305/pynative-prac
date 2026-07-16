import math


def combinations_and_permutations():
    n = 10
    k = 3
    combinations = math.comb(n, k)
    permutations = math.perm(n, k)
    print(f"Combinations for {n} items taken {k} at a time: {combinations}")
    print(f"Permutations for {n} items taken {k} at a time: {permutations}")


if __name__ == "__main__":
    combinations_and_permutations()
