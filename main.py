def main():

     try:
          # initialize Book list
          booksList = []
          infile = open("theBooksList.txt", "r")
          line = infile.readline()
          while line:
                    booksList.append(line.rstrip("\n").split(","))
                    line = infile.readline()
          infile.close()
     except FileNotFoundError:
          print("the <theBooksList.txt> file not found.")
          print("Starting with an new book list.")
          booksList = []

    

     choice = 0
     while choice != 4:
          print("*** Book Manager ***")
          print("1. Add a book")
          print("2. Lookup book")
          print("3. Display all books")
          print("4. Exit")
          choice = int(input())

          if choice == 1:
               print("Adding a book... ")
               nBook = input("Enter name of the book: ")
               nAuthor = input("Enter name of the author: ")
               nPages = input("Enter number of pages: ")
               booksList.append([nBook, nAuthor, nPages])

          elif choice == 2:
               print("Looking up a book... ")
               keyword = input("Enter Search Term: >>>")
               for book in booksList:
                    if keyword in book:
                         print(book)

          elif choice == 3:
               print("Displaying all books... ")
               for i in range(len(booksList)):
                    print(booksList[i])

          elif choice == 4:
                    print("Exiting... ")
     print("Program Terminated")

     #saving to txt file
     outfile = open("theBooksList.txt", "w")
     for book in booksList:
          outfile.write(",".join(book) + "\n")
     outfile.close()

if __name__ == "__main__":
        main()
        