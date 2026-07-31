class Book:

    def __init__(self, title, author, year, pages): # constructor , setups the initial data. 

        if not isinstance (year, int) or year < 0:
            raise ValueError (f" The year needs to be a integer not negative numbers.")
        #attributes - Store data unique to each book intance
        self.title = title 
        self.author = author
        self.year = year
        self.pages = pages
        self.checked_out = False  #all books starts available in the shelf.
       

    def __eq__(self, other_book): #define how instances of a class are compared using the ==

        if not isinstance(other_book, Book): #other is not a book 
            return False
        
        return (self.title.lower() == other_book.title.lower() and
                self.author.lower() == other_book.author.lower())
    
    def __lt__(self, other_book):  #less than <  allows comparing books based on publications years

        if not isinstance(other_book, Book):
            return False
        return self.year < other_book.year
    
    def __len__(self): #count pages on each book
        
      return (self.pages)
    
    def __str__(self):
        status  = "Available" if not self.checked_out else "checked out"
        return f"'{self.title}' by {self.author} ({self.pages} pages) -[{status}]"
        
    def __contains__(self, keyword):
        #Allows using 'keyword in book' to search within th title
        if not isinstance(keyword, str):
            return False
        
        #check to see if the keyword exist in the books title 
        return keyword.lower() in self.title.lower()

    def check_out(self):
        #this is a menthod that belongs to the class (Book)
        self.checked_out = True  #the book is borrow
    
    def return_book(self):
        self.checked_out = False  #The book is back in the shelf
    
        #converts the book object into a printable human readable string 
    def __repr__(self):
        return f"Book (title = '{self.title}', author = {self.author}, checked_out = {self.checked_out}, pages = {self.pages})"


class EBook (Book): #inherits everything from Book class -  Ebook child class
    def __init__(self, title, author, year, file_size_mb, pages):
        
        #calls parents "book" init by using super - setting up title, author and year 
        super().__init__(title,author,year, pages) 

        self.file_size_mb = file_size_mb #add the Ebook specific data
        self.active_checksouts = 0  #setup up a counter, so the ebook can be borrow at the same time more than once 
 
    #overriding the standar Book methods
    def check_out(self):
        #Add 1 to the counter
        self.active_checksouts +=1
        print (f"Checked out '{self.title}'. Total active readers: {self.active_checksouts}")

    def return_book(self):
        #only decreseases if someone has checked out.
        if self.active_checksouts > 0: 
            self.active_checksouts -= 1
            print (f"Return book '{self.title}', Active readers {self.active_checksouts}  ")
        else:
            print (f"No active checkout for this book '{self.title}' to return!")

    def __repr__(self):
        return f"EBook (title = '{self.title}', author = {self.author}, checked_out = {self.active_checksouts} file_size_mb = {self.file_size_mb} pages = {self.pages})"

class Catalog:
    """manages a collection of books and ebooks inside the list """
    def __init__(self):      
        self.books = [] #list to store all the books and ebooks isntances 

    def add_book(self, book):
        """add an existing book or ebook object to the list"""
    
        self.books.append(book)
        return book   
    
    def print_pages_(self):
        #print page count for each book 
        print ("\n-- Book Page Counts --")
        for book in self.books:
            print(f"{book.title}: {len(book)} page")
    
    def search_by_author(self, author):

        for book in self.books:  #substring matching (in) 
        
            if author.lower() in book.author.lower():
                return book.author
        return "Author not found"


    def search_by_title(self, keyword):#substring matching (in) 
        

        for book in self.books:

            if keyword.lower() in book.title.lower(): #title function
                return book.title   
       
        return "Not found"

    def get_available(self):  #loops through the items if it is not checked out it adds it to the available list and return it 
        available = []
        for book in self.books:
           #Ebook should be count as available because digital files don't run out of physical stocks.
           if isinstance(book,EBook) or book.checked_out == False:
                available.append(book)
        return available
    

    def summary(self):
    #print summary of all books, ebooks, counts the books in the self.books, and goes through the list to print each object. 
    
        
        total = len(self.books)
        print (f"\nTotal books/Ebooks in Catalog are {total}")

        for book in self.books:
            print (f"{book}")
  
           
# instance of 2 books and 1 ebook then adding to the catalog 
catalog = Catalog()
catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019, 150))
catalog.add_book(Book("Clean Code", "Robert Martin", 2008, 200))
catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2, 100))


#Search by author
results_by_author = catalog.search_by_author("ROBERT")
print (f"Author Found: {results_by_author}") 

#Search by title
results= catalog.search_by_title("clean")
print (f"Title Found: {results}")

#Check out index 0 ("Python Crash course")
catalog.books[0].check_out()

#available books.
available = catalog.get_available() 
print (f"\nAvailable: {len(available)} books")


book1 = Book("clean code", "Robert Martin", 2008, "pages = 200")
book2 = Book("clean code", "Robert Martin", 2008, "pages = 200")
print (f"\n__eq__ dunder")
print(book1 == book2)  #true

book1 = Book("clean code", "Robert Martin", 2008, "pages = 200")
book2 = Book("Python Crash Course", "Eric Matthes", 2019, "pages = 150")

print (f"\n__lt__ dunder")
print(book1 < book2) #true


print (f"\n__contains__ dunder")
print("python" in book1)
print("python" in book2)

catalog.books.sort() #sorts books from oldest to newest 

book1 = catalog.books[0]
print (f"\nPage count of book 1 : {len(book1)}")

catalog.print_pages_()
catalog.summary()

book_list = [
    Book("AI Engineering", "Chip Huyen", 2025, 100),
    Book("Clean Code", "Robert Martin", 2008, 200),
    Book("Python Crash Course", "Eric Matthes", 2019, 150)
]

#sorting 
sorted_books = sorted(book_list)

#print
print (f"\nSorted by year (oldest to newest)")
for book in sorted_books:
    print(book)    

"""TESTED

noeliaquiroga@Noelias-MacBook-Pro OOP % python3 library_catalog.py
Author Found: Robert Martin
Title Found: Clean Code

Available: 2 books

__eq__ dunder
True

__lt__ dunder
True

__contains__ dunder
False
True

Page count of book 1 : 200

-- Book Page Counts --
Clean Code: 200 page
Python Crash Course: 150 page
AI Engineering: 100 page

Total books/Ebooks in Catalog are 3
'Clean Code' by Robert Martin (200 pages) -[Available]
'Python Crash Course' by Eric Matthes (150 pages) -[checked out]
'AI Engineering' by Chip Huyen (100 pages) -[Available]

Sorted by year (oldest to newest)
'Clean Code' by Robert Martin (200 pages) -[Available]
'Python Crash Course' by Eric Matthes (150 pages) -[Available]
'AI Engineering' by Chip Huyen (100 pages) -[Available]
noeliaquiroga@Noelias-MacBook-Pro OOP % 




"""



