class Book: 
    def __init__(self, book_id, title, author, category):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        
    def display(self):
        print(f'Book ID: {self.book_id}')
        print(f'Title: {self.title}')
        print(f'Author: {self.author}')
        print(f'Category: {self.category}')

class Library:
    def __init__(self):
        self.books = []
        self.next_book_id = 1
    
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
    library = Library()
    
    while True:
        show_menu()
    
        choice = input('Enter your choice: ').strip()
    
        if choice == '1':
            print('\n=================== ADD BOOK ===================')
            title = input('Enter title: ').strip()
            author = input('Enter author: ').strip()
            category = input('Enter category: ').strip()
        
            if not title or not author or not category:
                print('[ERROR] All input fields are required.')
                continue
            
            book = library.add_book(title, author, category)
            print('\n[SUCCESS] Book added.')
            print(f'Book ID: {book.book_id}')
            
        elif choice == '2':
            library.view_books()
            
        elif choice == '3':
            print('\n=================== SEARCH BOOK ===================')
            keyword = input('Enter search keyword: ').strip()
            
            if not keyword:
                print('[ERROR] Enter a search keyword.')
                continue
            
            results = library.search_books(keyword)
            
            if len(results) == 0:
                print('[WARNING] No matching books found.')
            else:
                for book in results:
                    book.display()
                    print('-' * 42)
                
        elif choice == '0':
            print('Exiting the program...')
            break
        
        else:
            print('[ERROR] Invalid choice.')
                      
main()
        
