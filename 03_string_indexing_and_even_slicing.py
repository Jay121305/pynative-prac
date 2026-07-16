def even_index_characters(text):
    result = ""
    for index in range(0, len(text), 2):
        result += text[index]
    return result
