class MediaItem: # Defines the base class for a generic library item
    def __init__(self, title, author): # Initializes the object with title and author
        self.title = title # Sets the title attribute of the item
        self.author = author # Sets the author attribute of the item
        self.is_available = True # Sets the default availability status to True (available)

    def checkout(self): # Method to handle borrowing the item
        if self.is_available: # Checks if the item is currently available to be borrowed
            self.is_available = False # Updates the status to False (checked out)
            return "Successful checkout" # Returns a success message
        else: # Executes if the item is not available (already borrowed)
            return "Already out" # Returns an error message

    def return_item(self): # Method to handle returning the item
        if not self.is_available: # Checks if the item is currently checked out
            self.is_available = True # Updates the status back to True (available)
            
    def __str__(self): # Overrides the default string representation of the object
        if self.is_available: # Checks availability to determine the status string
            status = "Available" # Sets status text to "Available"
        else: # Executes if the item is checked out
            status = "Checked Out" # Sets status text to "Checked Out"
            
        return f"{self.title} by {self.author} [{status}]" # Returns the formatted string with item details
    
class Book(MediaItem): # Defines a subclass for books, inheriting from MediaItem
    def __init__(self, title, author, page_count): # Initializes the Book object including page count
        super().__init__(title, author) # Calls the parent class's __init__ method to set title and author
        self.page_count = page_count # Sets the specific page_count attribute for the book

    def __str__(self): # Overrides the string representation specifically for books
        if self.is_available: # Checks availability to determine the status string
            status = "Available" # Sets status text to "Available"
        else: # Executes if the item is checked out
            status = "Checked Out" # Sets status text to "Checked Out"
        return f"{self.title} by {self.author} {self.page_count} pages [{status}]" # Returns the formatted string including page count
    
class DVD(MediaItem): # Defines a subclass for DVDs, inheriting from MediaItem
    def __init__(self, title, author, duration): # Initializes the DVD object including duration
        super().__init__(title, author) # Calls the parent class's __init__ method to set title and author
        self.duration = duration # Sets the specific duration attribute for the DVD

    def checkout(self): # Overrides the checkout method specifically for DVDs
        print("Handle with care: Do not scratch the disc.") # Prints a specific warning message for DVDs
        return super().checkout() # Calls the parent class's checkout method to handle the actual borrowing logic
        
class LibraryCollection: # Defines a class to manage a collection of media items
    def __init__(self): # Initializes the collection
        self.items = [] # Creates an empty list to store the media objects
    
    def add_item(self, item): # Method to add a new item to the collection
        self.items.append(item) # Appends the passed item to the items list
    
    def list_available(self): # Method to list all currently available items
        available_titles = [] # Creates an empty list to store titles of available items
        for item in self.items: # Iterates through each item in the collection
            if item.is_available: # Checks if the current item is available
                available_titles.append(item.title) # Adds the title of the available item to the list
        return available_titles # Returns the final list of available titles