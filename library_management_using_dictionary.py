def add_item(books):
    key = int(input("Enter Book ID: "))
    value = input("Enter Book Title: ")
    books[key] = value

def remove_book(books):
    k = int(input("Enter the Book ID to remove: "))
    if k in books:
        del books[k]
        print("Book removed successfully.")
    else:
        print("Book ID not found.")

def search(books):
    ind = int(input("Search for a Book ID: "))
    if ind in books:
        print("Book found:", books[ind])
    else:
        print("Book not present.")

def updation(books):
    k = int(input("Enter the Book ID to update: "))
    if k in books:
        v = input("Enter the updated title: ")
        books[k] = v
        print("Book updated successfully.")
    else:
        print("Book ID not found.")

def display(books):
    if books:
        for (k, v) in books.items():
            print(k, v)
    else:
        print("No books available.")

def total_count(books):
    print("Total books:", len(books))

def bool_title_exists(books):
    v = input("Enter the title to check for: ")
    if v in books.values():
        print("Title exists.")
    else:
        print("Title does not exist.")

# Main Program
books = {}
n = int(input("Enter choice (1-8): "))
while n != 8:
    if n == 1:    
        add_item(books)
    elif n == 2:
        remove_book(books)
    elif n == 3:
        search(books)
    elif n == 4:
        updation(books)
    elif n == 5:
        display(books)
    elif n == 6:
        total_count(books)
    elif n == 7:
        bool_title_exists(books)
    else:
        print("Invalid choice, try again.")
    
    n = int(input("\nEnter choice (1-8): "))

print("Program exited.")
