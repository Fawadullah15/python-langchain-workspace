class Books:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
    def display_info(self):
        print(f"book_id: {self.book_id}, title: {self.title}, author: {self.author}")

obj = Books(1, "The Great Gatsby", "F. Scott Fitzgerald")
obj.display_info()
	
class Member:
	def __init__(self)