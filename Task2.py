# Create a single inheritance program for a Library system.
# Create a parent class named Book with:
# title
# author
# display_book_details() method

# class Book:
#     def __init__(self,title, author):
#         self.title = title
#         self.author = author
#     def display_book_details(self):
#         print(f"Book title: {self.title} \n Book author: {self.author}")
# book1 = Book('Harry Potter','J.K.Rowling')
# book2 = Book('Gitanjali','Rabindranath tagor')
# book1.display_book_details()

class Book:
    def __init__(self,title, author):
        self.title = title
        self.author = author
    def display_book_details(self):
        print(f"Book title: {self.title} \n Book author: {self.author}")

class IssuedBook(Book):
    def __init__(self, title, author, issued_to, issued_date):
        super().__init__(title, author)
        self.issued_to = issued_to 
        self.issued_data = issued_date
    def display_issued_book_details(self):
        self.display_book_details()
        print("issued to :", self.issued_to)
        print("Issued Date:", self.issued_data)

book1 = IssuedBook('Harry Potter','J.K.Rowling','John', '03-Feb-2026')
book2 = IssuedBook('Gitanjali','Rabindranath tagor','Abraham','04-02-2026')
book1.display_book_details()
book2.display_issued_book_details()
