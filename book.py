'''
- __init__  : title, author, pages (số trang > 0)
- __str__   : "title by author (pages pages)"
- @property : validate pages > 0
              validate title và author không rỗng
'''
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        return f"{self.title} by {self.author} ({self.pages}pages)"
        
    
    @property
    
    def pages(self):
        return self._pages 
    
    @pages.setter
    def pages(self, page):
        if not int(page) > 0:
            raise ValueError ("Invalid page")
        self._pages = int(page)
    
    @property
    
    def title(self):
        return self._title 
    
    @title.setter
    def title(self, t):
        if not t:
            raise ValueError ("Require title")
        self._title = t 
        
    @property
    
    def author(self):
        return self._author 
    
    @author.setter
    
    def author(self, a):
        if not a:
            raise ValueError ("Require author")
        self._author = a
        
def main():
    book = Book("Harry", "Rowling",300)
    print(book)
    try:
        book2 = Book("Harry","", 300)
    except ValueError as e:
        print (e)
        
    try:
        book3 = Book("Harry", "Rowling", -2)
    except ValueError as e:
        print(e)
main()      
        
    
    