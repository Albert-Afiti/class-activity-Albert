
import json
from datetime import datetime 

class Base: 
    def __init__(self, id, created_at=None, updated_at=None):
        self.id = id 
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
        
    def save(self, **obj):
        self.updated_at = datetime.now()
        
        filename = obj.get('title') or obj.get('name') 
        
        # JSON File Creation
        with open(f'{filename}.json', 'w') as f:
            json.dump(obj, f, default=str)
            
    @classmethod
    def load(cls, filename):
        with open(f'{filename}.json', 'r') as f:
            data = json.load(f)
            return cls(**data)
            

class Book(Base):
    def __init__(self, id, title, author, genre, year_published):
        super().__init__(id, created_at=datetime.now(), updated_at=datetime.now())
        self.title = title
        self.author = author
        self.genre = genre
        self.is_borrowed = False
        self.year_published = year_published
        
        
class User(Base):
    def __init__(self, id, name):
        super().__init__(id, created_at=datetime.now(), updated_at=datetime.now())
        self.name = name
        
    def borrow_book(self, book):
        if not book.is_borrowed:
            book.is_borrowed = True
            print(f"{self.name} has borrowed {book.title}.")
        else:
            print(f"{book.title} is already borrowed.")
        

book = Book(1, "The Lord of Mysteries", "Cuttlefish That Loves Diving", "Fantasy", 2018)
book.save(**book.__dict__)