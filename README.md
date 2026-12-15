# Book Contracts: A Many-to-Many Relationship in Python

A small object-oriented model for tracking publishing contracts on books that
can have several authors. An **Author** can have many **Books**, and a **Book**
can have many **Authors**. The two are connected through a **Contract**, which
records the date and royalties for each author–book deal.

## Features

- `Author`, `Book` and `Contract` classes, each keeping a class-level `all`
  list of every instance created.
- `Contract` acts as the intermediary (join) model, so authors and books find
  each other through their contracts rather than storing direct references.
- Validated `Contract` properties: an exception is raised if `author` is not an
  `Author`, `book` is not a `Book`, `date` is not a `str`, or `royalties` is not
  an `int`.
- Royalty totals per author, and lookup of all contracts signed on a given date.

## Class Overview

### `Book(title)`

| Member | Description |
| --- | --- |
| `title` | The book's title (string) |
| `Book.all` | Every `Book` instance created |
| `contracts()` | List of contracts involving this book |
| `authors()` | List of authors for this book, found through its contracts |

### `Author(name)`

| Member | Description |
| --- | --- |
| `name` | The author's name (string) |
| `Author.all` | Every `Author` instance created |
| `contracts()` | List of contracts this author has signed |
| `books()` | List of books for this author, found through their contracts |
| `sign_contracts(book, date, royalties)` | Creates and returns a new `Contract` (also available as `sign_contract`) |
| `total_royalties()` | Sum of royalties across all of this author's contracts |

### `Contract(author, book, date, royalties)`

| Member | Description |
| --- | --- |
| `author` | Must be an `Author` instance |
| `book` | Must be a `Book` instance |
| `date` | Must be a `str` |
| `royalties` | Must be an `int` |
| `Contract.all` | Every `Contract` instance created |
| `Contract.contracts_by_date(date)` | Class method returning all contracts with the given date |

## Usage

```python
from many_to_many import Author, Book, Contract

ada = Author("Ada")
grace = Author("Grace")
book = Book("Programming Pioneers")

ada.sign_contracts(book, "01/01/2024", 5000)
Contract(grace, book, "01/01/2024", 7000)

book.authors()                          # [ada, grace]
ada.books()                             # [book]
ada.total_royalties()                   # 5000
Contract.contracts_by_date("01/01/2024")  # both contracts

Contract(ada, "Not a book", "01/01/2024", 100)  # raises Exception
```

## Installation and Running Tests

The project uses [Pipenv](https://pipenv.pypa.io/) and `pytest`.

```bash
pipenv install
pipenv shell
pytest -v
```

## Screenshot

All 14 tests passing:

![pytest output showing all 14 tests passing](images/test-results.png)

## Project Structure

```
lib/
├── many_to_many.py          # Author, Book and Contract classes
└── testing/
    ├── conftest.py
    └── test_many_to_many.py # Test suite
```

## Resources

- [Original lab repository](https://github.com/learn-co-curriculum/python-oo-many-to-many-book-contracts-lab)
- [Python classes](https://docs.python.org/3/tutorial/classes.html)

## License

See [LICENSE.md](LICENSE.md).
