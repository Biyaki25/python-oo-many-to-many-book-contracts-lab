"""Many-to-many relationship between Authors and Books, joined through Contracts.

An Author can have many Books and a Book can have many Authors. The Contract
class is the intermediary ("join") model: every Contract links exactly one
Author to exactly one Book, along with the date and royalties of the deal.
Authors and Books never store each other directly; they derive their
relationships by searching Contract.all.
"""


class Author:
    """A writer who can sign contracts for one or more books."""

    # Registry of every Author instance ever created.
    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)

    def contracts(self):
        """Return every Contract signed by this author."""
        return [contract for contract in Contract.all if contract.author is self]

    def books(self):
        """Return the books this author is linked to, via their contracts."""
        return [contract.book for contract in self.contracts()]

    def sign_contract(self, book, date, royalties):
        """Create and return a new Contract between this author and `book`."""
        return Contract(self, book, date, royalties)

    # Alias matching the name used in the lab specification.
    sign_contracts = sign_contract

    def total_royalties(self):
        """Return the sum of royalties across all of this author's contracts."""
        return sum(contract.royalties for contract in self.contracts())


class Book:
    """A book that may be written by one or more authors."""

    # Registry of every Book instance ever created.
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    def contracts(self):
        """Return every Contract that involves this book."""
        return [contract for contract in Contract.all if contract.book is self]

    def authors(self):
        """Return the authors linked to this book, via its contracts."""
        return [contract.author for contract in self.contracts()]


class Contract:
    """Join model linking one Author to one Book with a date and royalties.

    Each attribute is a validated property: assigning a value of the wrong
    type raises an Exception, so an invalid Contract can never be created.
    """

    # Registry of every Contract instance ever created.
    all = []

    def __init__(self, author, book, date, royalties):
        # Assigning through the properties runs the validation below.
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise Exception("author must be an instance of Author")
        self._author = value

    @property
    def book(self):
        return self._book

    @book.setter
    def book(self, value):
        if not isinstance(value, Book):
            raise Exception("book must be an instance of Book")
        self._book = value

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if not isinstance(value, str):
            raise Exception("date must be a string")
        self._date = value

    @property
    def royalties(self):
        return self._royalties

    @royalties.setter
    def royalties(self, value):
        # bool is a subclass of int, so exclude it explicitly.
        if not isinstance(value, int) or isinstance(value, bool):
            raise Exception("royalties must be an integer")
        self._royalties = value

    @classmethod
    def contracts_by_date(cls, date):
        """Return all contracts whose date matches `date`, in creation order."""
        return [contract for contract in cls.all if contract.date == date]
