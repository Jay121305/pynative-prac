def merge_by_parity(first_list, second_list):
    result = []
    for number in first_list:
        if number % 2 != 0:
            result.append(number)
    for number in second_list:
        if number % 2 == 0:
            result.append(number)
    return result
