# syntax:-
# class parent_class:
#     def __init__(self,p1,p2)
#         self.p1 = p1
#         self.p2 = p2
#     def method_name(self):
#         # implementation

# class child_class(parent_class):
#     def __init__(self,p3,p4):
#         self.p3 = p3
#         self.p4 = p4
#     def method_name(self):
#         # implementation

# child_object = child_class()

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
    def display_books_details(self):
        print("the title of the book is", self.title)
        print("the author of the book is ", self.author)

class IssuedBooks(Book):
    def __init__(self, title, author, issued_to, issued_date):
        self.issued_to = issued_to
        self.issued_date = issued_date
        super().__init__(title, author)
    def display_issued_books_details(self):
        print("The title of the book is", self.title)
        print("The author of the book is", self.author)
        print("The name of the person issued to", self.issued_to)
        print("The date of issued is", self.issued_date)

IB = IssuedBooks("Python", "John","students", "04-02-2026")
IB.display_issued_books_details()
IB.display_books_details()