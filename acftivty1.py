class book:
    def __init__(self, title, author, is_borrowed = False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

        def borrow(self):
            self.is_borrowed = True

class library:
    def __init__(self):
        self.books = [3]