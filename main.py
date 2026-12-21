import json

from pathlib import Path
from tempfile import NamedTemporaryFile

DATA_FILE = Path(__file__).resolve().parent / 'data' / 'library.json'

class Storage:
    def __init__(self, path):
        self.path = Path(path)

    def ensure_data_directory(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self):
        with self.path.open('r', encoding='utf-8') as file:
            data = json.load(file)

        return Library.from_dict(data)

    def save(self, library):
        self.ensure_data_directory()

        data = library.to_dict()

        temporary = None

        try:
            with NamedTemporaryFile(mode='w', encoding='utf-8', dir=self.path.parent, delete=False) as file:
                temporary = Path(file.name)
                json.dump(data, file, indent=2, ensure_ascii=False)
                file.write('\n')
            temporary.replace(self.path)
            temporary = None

        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

def try_save(storage, library):

    try:
        storage.save(library)

    except (OSError, ValueError, TypeError) as error:
        print(f'[ERROR] Save failed: {error}')
        print(
            '[WARNING] Changes are still in memory. '
            'Fix the problem and try 0 again.'
        )
        return False

    print('[SAVED] Library data saved.')
    return True

def check_counter(value):

    if type(value) is not int or value < 1:
        raise ValueError(
            'Each next ID must be a positive integer.'
        )

def require_keys(data, keys):
    if not isinstance(data, dict) or set(data) != set(keys):
        raise ValueError(
            'Expected exactly these fields: ' + ', '.join(keys)
        )

def check_text_record(data, keys):
    require_keys(data, keys)

    for key in keys:
        value = data[key]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f'Invalid text in {key}.'
            )

def validate_email(email):
    if email.count('@') != 1:
        return False

    for character in email:
        if character.isspace():
            return False

    local, domain = email.split('@')

    if not local or '.' not in domain:
        return False

    for part in domain.split('.'):
        if not part:
            return False

    return True

def check_id(record_id, prefix, next_id, seen):
    digits = record_id[1:]

    if not digits.isascii() or not digits.isdecimal():
        raise ValueError(
            f'Invalid ID: {record_id}'
        )

    number = int(digits)

    if number < 1 or record_id != f'{prefix}{number:04d}':
        raise ValueError(
            f'Unexpected ID format: {record_id}'
        )

    if number >= next_id:
        raise ValueError(
            f'Next {prefix} ID must be higher than {record_id}'
        )

    if record_id in seen:
        raise ValueError(
            f'Repeated ID: {record_id}'
        )

    seen.add(record_id)

class Book: 
    def __init__(self, book_id, title, author, category):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        
    def display(self):
        print()
        print(f'Book ID: {self.book_id}')
        print(f'Title: {self.title}')
        print(f'Author: {self.author}')
        print(f'Category: {self.category}')

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category
        }

    @classmethod
    def from_dict(cls, data):
        check_text_record(data, ['book_id', 'title', 'author', 'category'])

        return cls(
            data['book_id'],
            data['title'],
            data['author'],
            data['category']
        )

class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email

    def display(self):
        print()
        print(f'Member ID: {self.member_id}')
        print(f'Name: {self.name}')
        print(f'Email: {self.email}')

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        check_text_record(data, ['member_id', 'name', 'email'])

        if not validate_email(data['email']):
            raise ValueError(
                'Invalid saved member email.'
            )

        return cls(
            data['member_id'],
            data['name'],
            data['email']
        )

class Library:
    def __init__(self):
        self.books = []
        self.next_book_id = 1

        self.members = []
        self.next_member_id = 1

    def to_dict(self):
        books = []

        for book in self.books:
            books.append(book.to_dict())

        members = []

        for member in self.members:
            members.append(member.to_dict())

        return {
            'books': books,
            'next_book_id': self.next_book_id,
            'members': members,
            'next_member_id': self.next_member_id
        }

    @classmethod
    def from_dict(cls, data):

        require_keys(data, ['books', 'members', 'next_book_id', 'next_member_id'])

        if not isinstance(data['books'], list) or not isinstance(data['members'], list):
            raise ValueError(
                'Books and members must be lists.'
            )

        check_counter(data['next_book_id'])
        check_counter(data['next_member_id'])

        library = cls()

        library.next_book_id = data['next_book_id']
        library.next_member_id = data['next_member_id']

        seen = set()

        for row in data['books']:
            book = Book.from_dict(row)
        
            check_id(book.book_id, 'B', library.next_book_id, seen)

            library.books.append(book)

        for row in data['members']:
            member = Member.from_dict(row)

            check_id(member.member_id, 'M', library.next_member_id, seen)

            library.members.append(member)

        return library
    
    def add_book(self, title, author, category):
        book_id = f'B{self.next_book_id:04d}'
        
        book = Book(book_id, title, author, category)
        self.books.append(book)
        
        self.next_book_id += 1
        return book
        
    def view_books(self):
        print('\n=================== BOOK CATALOG ===================')
        if len(self.books) == 0:
            print('\n[WARNING] No books registered yet.\n')
            print('-' * 53)
            return
            
        print(f'{'ID':<9}{'Title':<25}{'Category':<8}')
        print('-' * 53)
        
        for book in self.books:
            print(f'{book.book_id:<9}{book.title:<25}{book.category:<8}')
        print('-' * 53)
        print(f'Total books: {len(self.books)}')
        
    def search_books(self, keyword):
        results = []
        
        for book in self.books:
            if (keyword.lower() in book.title.lower() 
                or keyword.lower() in book.author.lower()
            ):
                results.append(book)
                
        return results

    def find_book(self, book_id):
        book_id = book_id.strip().upper()

        for book in self.books:
            if book.book_id == book_id:
                return book

        return None

    def edit_book(self, book_id, title, author, category):
        book = self.find_book(book_id)

        if book is None:
            return False

        book.title = title.strip() or book.title
        book.author = author.strip() or book.author
        book.category = category.strip() or book.category

        return True

    def delete_book(self, book_id):
        book = self.find_book(book_id)

        if book is None:
            return False

        self.books.remove(book)
        return True

    def register_member(self, name, email):
        name = name.strip()
        email = email.strip()

        if not name or not validate_email(email):
            return None

        member_id = f'M{self.next_member_id:04d}'

        member = Member(member_id, name, email)

        self.members.append(member)
        self.next_member_id += 1
        return member

    def find_member(self, member_id):
        member_id = member_id.strip().upper()

        for member in self.members:
            if member.member_id == member_id:
                return member

        return None

    def edit_member(self, member_id, name, email):
        member = self.find_member(member_id)

        if member is None:
            return False

        new_name = name.strip() or member.name
        new_email = email.strip() or member.email

        if not validate_email(new_email):
            return False

        member.name = new_name
        member.email = new_email

        return True

    def delete_member(self, member_id):
        member = self.find_member(member_id)

        if member is None:
            return False

        self.members.remove(member)

        return True

def add_book_prompt(library):
    print('\n=================== ADD BOOK ===================')
    title = input('Enter title: ').strip()
    author = input('Enter author: ').strip()
    category = input('Enter category: ').strip()
            
    if not title or not author or not category:
        print('[ERROR] All input fields are required.')
        return
                
    book = library.add_book(title, author, category)
    print('\n[SUCCESS] Book added.')
    print(f'Book ID: {book.book_id}')

def search_books_prompt(library):
    print('\n=================== SEARCH BOOK ===================')
    keyword = input('Enter search keyword: ').strip()
                
    if not keyword:
        print('\n[ERROR] Enter a search keyword.')
        return
                
    results = library.search_books(keyword)
                
    if len(results) == 0:
        print('\n[WARNING] No matching books found.')
    else:
        for book in results:
            book.display()
            print('-' * 42)

def edit_book_prompt(library):
    print('\n=================== EDIT BOOK ===================')
    book_id = input('Enter the Book ID: ')

    book = library.find_book(book_id)

    if book is None:
        print('\n[ERROR] Book not found.')
        return

    print('-' * 42)
    book.display()
    print('-' * 42)
    print('Press Enter to keep the current value.')

    title = input('New title: ')
    author = input('New author: ')
    category = input('New category: ')

    if library.edit_book(book_id, title, author, category):
        print(f'\n[SUCCESS] Updated {book.book_id}.')

def confirm_delete():
    while True:
        answer = input('Confirm deletion (y/n): ').strip().lower()

        if answer == 'y':
            return True
        elif answer == 'n':
            return False
        print('Please enter y or n.')

def delete_book_prompt(library):
    print('\n=================== DELETE BOOK ===================')
    book_id = input('Enter the Book ID: ')

    book = library.find_book(book_id)

    if book is None:
        print('\n[ERROR] Book not found.')
        return

    print('-' * 42)
    book.display()
    print('-' * 42)

    if not confirm_delete():
        print('\n[INFO] Deletion cancelled.')
        return
    if library.delete_book(book_id):
        print(f'\n[SUCCESS] Deleted {book.book_id}.')

def register_member_prompt(library):
    print('\n=================== REGISTER MEMBER ===================')
    name = input('Enter name: ')
    email = input('Enter email: ')

    member = library.register_member(name, email)

    if member is None:
        print('\n[ERROR] Enter a name and a valid email.')
        return

    print('\n[SUCCESS] Member registered.')
    print(f'Member ID: {member.member_id}')

def show_members(members):
    print('\n=================== MEMBERS ===================')

    if not members:
        print('\n[WARNING] No members registered yet.\n')
        print('-' * 53)
        return

    print(f'{'ID':<9}{'Name':<15}{'Email':<15}')
    print('-' * 53)

    for member in members:
        print(f'{member.member_id:<9}{member.name:<15}{member.email:<15}')
            
    print('-' * 53)
    print(f'Total members: {len(members)}')

def edit_member_prompt(library):
    print('\n=================== EDIT MEMBER ===================')
    member_id = input('Enter Member ID: ')

    member = library.find_member(member_id)

    if member is None:
        print('\n[ERROR] Member not found.')
        return

    print('-' * 42)
    member.display()
    print('-' * 42)

    print('Press Enter to keep the current value.')
    
    name = input('New name: ')
    email = input('New email: ')

    if library.edit_member(member_id, name, email):
        print(f'\n[SUCCESS] Updated {member.member_id}.')
    else:
        print('\n[ERROR] Invalid email. No changes made.')

def delete_member_prompt(library):
    print('\n=================== DELETE MEMBER ===================')
    member_id = input('Enter Member ID: ')

    member = library.find_member(member_id)

    if member is None:
        print('\n[ERROR] Member not found.')
        return

    print('-' * 42)
    member.display()
    print('-' * 42)

    if not confirm_delete():
        print('\n[INFO] Deletion cancelled.')
        return
    if library.delete_member(member_id):
        print(f'\n[SUCCESS] Deleted {member.member_id}.')
    
def show_menu():
    print('\n' + '=' * 42)
    print('       LIBRARY MANAGEMENT SYSTEM')
    print('=' * 42)
    
    print('[1] Add Book')
    print('[2] View All Books')
    print('[3] Search Books')
    print('[4] Register Member')
    print('[5] View Members')
    print('[6] Borrow Book')
    print('[7] Return Book')
    print('[8] View Borrowing History')
    print('[9] Library Statistics')
    print('[10] Edit Book')
    print('[11] Delete Book')
    print('[12] Edit Member')
    print('[13] Delete Member')
    print('[0] Save and Exit')
    
    print('-' * 42)
        
def main():
    storage = Storage(DATA_FILE)

    try:
        library = storage.load()

    except FileNotFoundError:
        library = Library()
        print('[INFO] No data file found.')
        print('Starting an empty library.')

    except json.JSONDecodeError as error:
        print(
            f'[ERROR] Invalid JSON at line '
            f'{error.lineno}, column {error.colno}.'
        )

        print('The original file was left unchanged.')
        return

    except (OSError, ValueError, RecursionError) as error:
        print(f'[ERROR] Cannot load data: {error}')
        return

    else:
        print(
            f'[LOADED] Books: {len(library.books)}'
            f'| Members: {len(library.members)}'
        )

    unsaved = False
    
    while True:
        show_menu()

        if unsaved:
            print(
                '[WARNING] Unsaved changes. '
                'Select 0 to retry saving and exit.'
            )
    
        choice = input('Enter your choice: ').strip()

        if choice == '0':
            if try_save(storage, library):
                print('Exiting the program...')
                break

            unsaved = True
            continue

        before = library.to_dict()
    
        if choice == '1':
            add_book_prompt(library)
            
        elif choice == '2':
            library.view_books()
            
        elif choice == '3':
            search_books_prompt(library)

        elif choice == '4':
            register_member_prompt(library)

        elif choice == '5':
            show_members(library.members)

        elif choice == '10':
            edit_book_prompt(library)

        elif choice == '11':
            delete_book_prompt(library)

        elif choice == '12':
            edit_member_prompt(library)

        elif choice == '13':
            delete_member_prompt(library)
        
        else:
            print('[ERROR] Invalid choice.')
            continue

        if library.to_dict() != before:
            unsaved = not try_save(storage, library)
                      
main()