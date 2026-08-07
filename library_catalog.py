"""
Build a Library Catalog
Class hierarchy for managing a collection of books.
"""


class Book:
    def __init__(self, title, author, year):
        if not isinstance(year, int) or year <= 0:
            raise ValueError("year must be a positive integer")
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            raise RuntimeError(f"'{self.title}' is already checked out")
        self.checked_out = True

    def return_book(self):
        if not self.checked_out:
            raise RuntimeError(f"'{self.title}' is not checked out")
        self.checked_out = False

    def __repr__(self):
        status = "checked out" if self.checked_out else "available"
        return f"'{self.title}' by {self.author} ({status})"


class EBook(Book):
    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.file_size_mb = file_size_mb
        # Use a counter so multiple people can check out the same ebook
        self._checkout_count = 0

    def check_out(self):
        self._checkout_count += 1
        self.checked_out = self._checkout_count > 0

    def return_book(self):
        if self._checkout_count == 0:
            raise RuntimeError(f"'{self.title}' has no active checkouts")
        self._checkout_count -= 1
        self.checked_out = self._checkout_count > 0

    def __repr__(self):
        status = f"checked out ({self._checkout_count})" if self._checkout_count > 0 else "available"
        return f"'{self.title}' by {self.author} [{self.file_size_mb} MB] ({status})"


class Catalog:
    def __init__(self):
        self._books = []

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Only Book or EBook instances can be added")
        self._books.append(book)

    def search_by_author(self, author):
        author_lower = author.lower()
        return [b for b in self._books if b.author.lower() == author_lower]

    def search_by_title(self, keyword):
        keyword_lower = keyword.lower()
        return [b for b in self._books if keyword_lower in b.title.lower()]

    def get_available(self):
        return [b for b in self._books if not b.checked_out]

    def summary(self):
        total = len(self._books)
        available = len(self.get_available())
        checked_out = total - available
        ebooks = sum(1 for b in self._books if isinstance(b, EBook))
        print(f"Catalog Summary")
        print(f"  Total books : {total}")
        print(f"  Available   : {available}")
        print(f"  Checked out : {checked_out}")
        print(f"  EBooks      : {ebooks}")


# ------------------------------------------------------------------
# Quick demonstration / smoke test
# ------------------------------------------------------------------
if __name__ == "__main__":
    catalog = Catalog()

    # Regular books
    b1 = Book("The Hobbit", "J.R.R. Tolkien", 1937)
    b2 = Book("1984", "George Orwell", 1949)
    b3 = Book("Dune", "Frank Herbert", 1965)

    # EBooks
    e1 = EBook("Python Crash Course", "Eric Matthes", 2019, 12.5)
    e2 = EBook("Clean Code", "Robert C. Martin", 2008, 8.2)

    for book in (b1, b2, b3, e1, e2):
        catalog.add_book(book)

    print("=== Initial catalog ===")
    catalog.summary()
    print()

    # Check out a physical book and an ebook (multiple times)
    b1.check_out()
    e1.check_out()
    e1.check_out()          # second concurrent checkout

    print("=== After some checkouts ===")
    for book in catalog._books:
        print(book)
    print()
    catalog.summary()
    print()

    # Search demos
    print("Search by author 'J.R.R. Tolkien':", catalog.search_by_author("J.R.R. Tolkien"))
    print("Search by title keyword 'code':", catalog.search_by_title("code"))
    print("Available books:", catalog.get_available())
