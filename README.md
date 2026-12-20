# Library Management System

A Python command-line application for cataloging books and managing library members. Each copy of a book gets its own ID, so you can find every copy by title and update just the one you want.

This project teaches object-oriented Python by building a working library one feature at a time. The current version covers the book catalog and member registry.

> [!IMPORTANT]
> Records live in memory. Closing the program clears all books and members. The next run starts with an empty library and resets the ID counters.

## Quick Start

Use Python 3. No third-party packages are required. Open a terminal in the folder containing [`main.py`](./main.py) and run the command for your system.

### Windows

```powershell
python main.py
```

### Linux / macOS

```bash
python3 main.py
```

Enter a menu number and press **Enter**. Choose `0` to exit.

## Menu

| Action | Books | Members |
| --- | --- | --- |
| Create | `1` Add a book | `4` Register a member |
| List | `2` View all books | `5` View all members |
| Search | `3` Find by title, author, or ID | — |
| Edit | `10` Edit a book | `12` Edit a member |
| Delete | `11` Delete a book | `13` Delete a member |

Options `6`–`9` are reserved for borrowing, returns, loan history, and statistics.

## Example Usage

### Adding Books

Start with an empty library. Choose `1` twice to add two copies of *Dune* by Frank Herbert. Give the first copy the category `Science Fiction` and deliberately enter `History` for the second.

### Searching Books

Choose `3`, press **Enter** at the field prompt to search both title and author, then type `dun`.

```text
Found 2 matching book(s).
B001 | Dune | Frank Herbert | Science Fiction
B002 | Dune | Frank Herbert | History
Total books: 2
```

### Editing Books

Choose `10` and enter `B002`. Press **Enter** for the title and author to keep their current values. Enter `Science Fiction` for the new category.

```text
[OK] Updated B002.
```

Choose `2` to verify that the second copy now has the correct category and both copies kept their original IDs.

```text
B001 | Dune | Frank Herbert | Science Fiction
B002 | Dune | Frank Herbert | Science Fiction
Total books: 2
```

## How Records Work

- **Search** matches part of a title or author regardless of case. An ID search requires the full ID. Both `b002` and `B002` work.
- **Registration** requires a name and an email that passes a basic format check.
- **Editing** allows users to preserve existing values by leaving input fields empty.
- **Validation** prevents invalid input from partially updating existing records.
- **Deletion** requires confirmation before removing a record.
- **ID Generation** automatically assigns unique identifiers without reusing deleted IDs during the current session.

## Code Structure

The application currently lives in `main.py`. Three classes keep the records and library operations separate from the terminal prompts.

| Class | Responsibility |
| --- | --- |
| `Book` | Stores a book's ID, title, author, and category. |
| `Member` | Stores a member's ID, name, and email. |
| `Library` | Manages collections, generates IDs, and handles library operations. |

The `main()` function creates one `Library` instance before the menu loop starts. Each menu action works with the same instance, allowing records to remain accessible throughout the session.

## Programming Concepts

This project progressively introduces fundamental Python and software engineering concepts.

- Object-Oriented Programming (OOP)
- Classes and Objects
- Encapsulation
- Composition
- Lists and Data Collections
- CRUD Operations
- Input Validation
- Linear Search
- Functions and Methods
- Separation of Concerns
- Code Refactoring

## Development Roadmap

### Session 1 — Book Management

- [x] Initialize the project
- [x] Create the Book class
- [x] Create the Library class
- [x] Implement interactive CLI
- [x] Add books
- [x] View all books
- [x] Search books
- [x] Generate book IDs automatically

### Session 2 — Member Management and CRUD Operations

- [x] Register members
- [x] View registered members
- [x] Edit books
- [x] Delete books
- [x] Edit members
- [x] Delete members
- [x] Implement email validation
- [x] Implement deletion confirmation
- [x] Improve search functionality
- [x] Refactor existing code

### Session 3 — Data Persistence

- [ ] Save book records
- [ ] Save member records
- [ ] Preserve ID counters
- [ ] Load existing records at startup
- [ ] Restore objects from stored data

### Session 4 — Borrowing and Returning

- [ ] Implement loan management
- [ ] Borrow books
- [ ] Return books
- [ ] Track book availability
- [ ] Prevent deletion of borrowed books
- [ ] Track member borrowing activity

## Project Philosophy

This project follows an incremental development approach. Each session introduces new functionality while improving the existing implementation.

The goal is to understand how a software project evolves from a simple Python script into a maintainable application through practical problem-solving, object-oriented design, and continuous refactoring.

## Author

**Htoo Myat**

Computer Engineering  
King Mongkut's University of Technology Thonburi (KMUTT)
