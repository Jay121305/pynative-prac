def find_duplicates(values):
    seen = set()
    duplicates = []
    duplicate_seen = set()
    for value in values:
        if value in seen:
            if value not in duplicate_seen:
                duplicates.append(value)
                duplicate_seen.add(value)
        else:
            seen.add(value)
    return duplicates
