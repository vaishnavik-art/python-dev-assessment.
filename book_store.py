class Book:
    def __init__(self, title, author, isbn, publication_year):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publication_year = publication_year

    def get_age(self):
        return 2025 - self.public_year

    def get_summary(self):
        return "Title: " + self.title + ", Author: " + self.author + ", Published: " + str(self.publication_year)