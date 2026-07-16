import math


def logarithm_examples():
    number = 1000
    natural_log = math.log(number)
    base_10_log = math.log10(number)
    print(f"Natural log of {number}: {natural_log}")
    print(f"Verified by exp: {math.exp(natural_log)}")
    print(f"Base-10 log of {number}: {base_10_log}")
    print(f"Verified by power of 10: {10 ** base_10_log}")


if __name__ == "__main__":
    logarithm_examples()
