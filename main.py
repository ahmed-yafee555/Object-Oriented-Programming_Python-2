class Library:
    def __init__(self, list_of_books, name):
        self.bookList = list_of_books
        self.name = name
        self.lendDict = {}
    
    def displayBooks(self):
        print(f"We have the following books in our library: {self.name}")
        for book in self.bookList:
            print(book)
            
        def lendBook(self, user, book):
            if book not in self.booksList:
                print("Sorry, we don't have that book.")
            elif book in self.lendDict:
                print(f"The book is already being used.")
            else:
                self.lenDict[book] = user
                print("Lender-Book database has been updated. You can take the book now.")
                
        
    def addBook(self, book):
        self.bookList.append(book)
        print(f"{book} has been added to the book list.")
        
    def returnBook(self, book):
        if book in self.lendDict:
            del self.lendDict[book]
            print("Boook has been returned.")
        else:
            print("That book wasn't borrwed from us")
            
if __name__ == '__main__':
    books = Library(['Python','Rich Dad Poor Dad', 'Harry Potter', 'C++ Basics', 'Algorithims by CLRS'], "Ultra Knowledge")
    
    user_name = input("welcome to Ultra Knowledge Library. Please enter your name")
    
    while True:
        print(f"\nHello {user_name}, welcome to the {books.name} library. Please choose an option: ")
        print("1. Display Books\n2. Lnd a book\n3. Add a book\n4. return a book\n5. Quit")
        user_choice = input('Enter your chice to continue')
        
        if user_choice not in ['1', '2', '3', '4', '5']:
            print('Please enter a valid option')
            continue
        