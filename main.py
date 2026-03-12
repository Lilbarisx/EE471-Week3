from custom_classes import MediaItem, Book, DVD, LibraryCollection # Imports the necessary classes from the custom module

book1 = Book("Dune", "Frank Herbert", 896) # Creates a Book instance with title, author, and page count
movie1 = DVD("Good Time", "Benny & Josh Safdie", 101) # Creates a DVD instance with title, author, and duration

print(book1.checkout()) # Checks out the book and prints the returned success message
print(book1) # Prints the string representation of the book to verify its updated status

my_library = LibraryCollection() # Initializes a new library collection container
my_library.add_item(book1) # Adds the book1 object to the library collection
my_library.add_item(movie1) # Adds the movie1 object to the library collection
print(my_library.list_available()) # Lists and prints the titles of items that are currently available in the collection