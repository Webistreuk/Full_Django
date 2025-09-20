from .models import Author, Book

def populate_database():
    author1 = Author.objects.create(name="Лев Толстой", country="Россия")
    author2 = Author.objects.create(name="Фёдор Достоевский", country="Россия")
    author3 = Author.objects.create(name="Эрнест Хемингуэй", country="США")
    
    books_data = [
        {"author": author1, "title": "Война и мир", "published_year": 1869, "is_available": True},
        {"author": author1, "title": "Анна Каренина", "published_year": 1877, "is_available": False},
        {"author": author2, "title": "Преступление и наказание", "published_year": 1866, "is_available": True},
        {"author": author2, "title": "Идиот", "published_year": 1869, "is_available": True},
        {"author": author3, "title": "Старик и море", "published_year": 1952, "is_available": True},
        {"author": author3, "title": "По ком звонит колокол", "published_year": 1940, "is_available": False},
    ]
    
    for book_data in books_data:
        Book.objects.create(**book_data)
    
    print("База данных успешно заполнена!")

if __name__ == "__main__":
    populate_database()