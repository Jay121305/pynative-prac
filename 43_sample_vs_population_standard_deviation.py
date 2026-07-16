import statistics


def standard_deviation_examples():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    sample_std = statistics.stdev(data)
    population_std = statistics.pstdev(data)
    print(f"Sample standard deviation: {sample_std}")
    print(f"Population standard deviation: {population_std}")
    print("Use sample standard deviation for a sample of data and population standard deviation for the full dataset.")


if __name__ == "__main__":
    standard_deviation_examples()
