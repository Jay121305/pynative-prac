def invert_author_books(author_books):
    inverted = {}
    for author, books in author_books.items():
        for book in books:
            inverted[book] = author
    return inverted
