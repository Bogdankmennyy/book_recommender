# Write a function that returns:
#
# * the most popular book NOT owned by the given person,
# * the number of people who own it.
# Example:
# 'John' -> (9, 3)
# 'Kate' -> (1, 3)

bibliophiles = {
    'John': {1, 2, 7, 11, 29},
    'Mary': {7, 9, 11, 5},
    'Jane': {1, 4, 5},
    'Bill': {7, 11, 1, 2, 9},
    'Kate': {4, 5, 9, 11}
}

def get_most_popular_unowned(person_name, bibliophiles):
    owned_by_person = bibliophiles[person_name]
    book_counts = {}
    for books in bibliophiles.values():
        for book in books:
            if book in book_counts:
                book_counts[book] += 1
            else:
                book_counts[book] = 1

            sorted_books = sorted(book_counts.items(), key=lambda x: x[1], reverse=True)

            for book, count in sorted_books:
                if book not in owned_by_person:
                    return (book, count)

            return None

print('John', get_most_popular_unowned('John', bibliophiles))
print('Kate', get_most_popular_unowned('Kate', bibliophiles))


