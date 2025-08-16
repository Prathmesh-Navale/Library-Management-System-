# Write a program to create a Simple library system

# option 1 : Add Book
# option 2 : Search Book
# option 3 : Delete Book
# option 4 : Borrow Book
# option 5 : Return Book
'''
{
    10111:{
            "title":"Name",
            "Author_name":"String",
            "Genre":"String",
            "Price":123 (Integer),
            "Published_by":"String",
            "Availabilty_status":True(Boolean),
            "Borrow_by":"String",
            "Borrow_date":"String",
            "Return_date":"String",
    },
    10112:{
            "title":"Name",
            "Author_name":"String",
            "Genre":"String",
            "Price":123 (Integer),
            "Published_by":"String",
            "Availabilty_status":True(Boolean),
            "Borrow_by":"String",
            "Borrow_date":"String",
            "Return_date":"String",
    },
}
'''
import datetime as dt
import random
library = {
    10111: {
        "title": "To Kill a Mockingbird",
        "Author_name": "Harper Lee",
        "Genre": "Fiction",
        "Price": 350,
        "Published_by": "J.B. Lippincott & Co.",
        "Availability_status": True,
        "Borrow_by": "",
        "Borrow_date": "",
        "Return_date": "",
    },
    10112: {
        "title": "The Great Gatsby",
        "Author_name": "F. Scott Fitzgerald",
        "Genre": "Classic",
        "Price": 299,
        "Published_by": "Charles Scribner's Sons",
        "Availability_status": False,
        "Borrow_by": "Rohit Sharma",
        "Borrow_date": "2025-08-01",
        "Return_date": "2025-08-15",
    },
    10113: {
        "title": "Atomic Habits",
        "Author_name": "James Clear",
        "Genre": "Self-help",
        "Price": 499,
        "Published_by": "Penguin Random House",
        "Availability_status": True,
        "Borrow_by": "",
        "Borrow_date": "",
        "Return_date": "",
    },
    10114: {
        "title": "1984",
        "Author_name": "George Orwell",
        "Genre": "Dystopian",
        "Price": 280,
        "Published_by": "Secker & Warburg",
        "Availability_status": False,
        "Borrow_by": "Ananya Verma",
        "Borrow_date": "2025-07-20",
        "Return_date": "2025-08-05",
    },
    10115: {
        "title": "Pride and Prejudice",
        "Author_name": "Jane Austen",
        "Genre": "Romance",
        "Price": 320,
        "Published_by": "T. Egerton",
        "Availability_status": True,
        "Borrow_by": "",
        "Borrow_date": "",
        "Return_date": "",
    },
    10116: {
        "title": "The Alchemist",
        "Author_name": "Paulo Coelho",
        "Genre": "Adventure",
        "Price": 400,
        "Published_by": "HarperCollins",
        "Availability_status": True,
        "Borrow_by": "",
        "Borrow_date": "",
        "Return_date": "",
    },
    10117: {
        "title": "The Power of Habit",
        "Author_name": "Charles Duhigg",
        "Genre": "Self-help",
        "Price": 450,
        "Published_by": "Random House",
        "Availability_status": False,
        "Borrow_by": "Vikram Singh",
        "Borrow_date": "2025-07-28",
        "Return_date": "2025-08-12",
    },
    10118: {
        "title": "Sapiens: A Brief History of Humankind",
        "Author_name": "Yuval Noah Harari",
        "Genre": "History",
        "Price": 550,
        "Published_by": "Harvill Secker",
        "Availability_status": True,
        "Borrow_by": "",
        "Borrow_date": "",
        "Return_date": "",
    },
    10119: {
        "title": "The Catcher in the Rye",
        "Author_name": "J.D. Salinger",
        "Genre": "Fiction",
        "Price": 310,
        "Published_by": "Little, Brown and Company",
        "Availability_status": False,
        "Borrow_by": "Neha Kulkarni",
        "Borrow_date": "2025-08-03",
        "Return_date": "2025-08-18",
    }
    # ,
    # 10120: {
    #     "title": "The Psychology of Money",
    #     "Author_name": "Morgan Housel",
    #     "Genre": "Finance",
    #     "Price": 420,
    #     "Published_by": "Harriman House",
    #     "Availability_status": True,
    #     "Borrow_by": "",
    #     "Borrow_date": "",
    #     "Return_date": "",
    # }
}

while True:
    print("\033[1m" + "="*40)
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("="*40 + "\033[0m")

    print("\n----- Library Menu -----")
    print("1 : Add Book")
    print("2 : Search Book")
    print("3 : Delete Book")
    print("4 : Borrow Book")
    print("5 : Return Book")
    print("6 : Exit")

    choice = input("Enter your option (1-6): ")

    # -------------------- ADD BOOK --------------------
    if choice == '1':
        Book_id = random.randint(10000, 99999)
        while Book_id in library:
            Book_id = random.randint(10000, 99999)

        print("Generated Book ID:", Book_id)

        title = input("Enter Book Title: ")
        Author_name = input("Enter Author Name: ")
        Genre = input("Enter Book Genre: ")
        Published_by = input("Enter Publisher: ")
        Price = int(input("Enter Price: "))

        library[Book_id] = {
            "title": title,
            "Author_name": Author_name,
            "Genre": Genre,
            "Published_by": Published_by,
            "Price": Price,
            "Availability_status": True,
            "Borrow_by": "",
            "Borrow_date": "",
            "Return_date": ""
        }
        print("✅ Book Added Successfully!")

    # -------------------- SEARCH BOOK --------------------
    elif choice == '2':
        print("\nSearch by: a. Book ID  b. Genre  c. Title")
        search_choice = input("Enter choice (a/b/c): ").lower()

        if search_choice == 'a':
            b_id = int(input("Enter Book ID: "))
            if b_id in library:
                for k, v in library[b_id].items():
                    print(f"{k}: {v}")
            else:
                print("❌ Book Not Found")

        elif search_choice == 'b':
            genre = input("Enter Genre: ").lower()
            found = False
            for id, book in library.items():
                if book["Genre"].lower() == genre:
                    print(f"\nBook ID: {id}")
                    for k, v in book.items():
                        print(f"{k}: {v}")
                    found = True
            if not found:
                print(f"❌ No books found in Genre: {genre}")

        elif search_choice == 'c':
            b_title = input("Enter Book Title: ").lower()
            found = False
            for id, book in library.items():
                if book["title"].lower() == b_title:
                    print(f"\nBook ID: {id}")
                    for k, v in book.items():
                        print(f"{k}: {v}")
                    found = True
            if not found:
                print(f"❌ No book found with title: {b_title}")

        else:
            print("❌ Invalid Choice")

    # -------------------- DELETE BOOK --------------------
    elif choice == '3':
        Book_id = int(input("Enter Book ID to delete: "))
        if Book_id in library:
            del library[Book_id]
            print("✅ Book Deleted")
        else:
            print("❌ Book Not Found")

    # -------------------- BORROW BOOK --------------------
    elif choice == '4':
        Book_id = int(input("Enter Book ID to borrow: "))
        if Book_id in library:
            if library[Book_id]['Availability_status']:
                borrower = input("Enter Borrower's Name: ")
                borrow_date = dt.date.today()
                return_date = borrow_date + dt.timedelta(days=15)

                library[Book_id]['Availability_status'] = False
                library[Book_id]['Borrow_by'] = borrower
                library[Book_id]['Borrow_date'] = str(borrow_date)
                library[Book_id]['Return_date'] = str(return_date)

                print(f"✅ Book Borrowed. Return by: {return_date}")
            else:
                print(f"❌ Book already borrowed by {library[Book_id]['Borrow_by']}, "
                      f"due on {library[Book_id]['Return_date']}")
        else:
            print("❌ Invalid Book ID")

    # -------------------- RETURN BOOK --------------------
    elif choice == '5':
        Book_id = int(input("Enter Book ID to return: "))
        if Book_id in library:
            if not library[Book_id]['Availability_status']:
                today = dt.date.today()
                borrow_date = dt.datetime.strptime(library[Book_id]['Borrow_date'], "%Y-%m-%d").date()
                days_borrowed = (today - borrow_date).days

                if days_borrowed > 15:
                    fine = (days_borrowed - 15) * 2
                    print(f"⚠ Late return by {days_borrowed - 15} days. Fine: ₹{fine}")
                else:
                    print("✅ Book returned on time.")

                # Reset book status
                library[Book_id]['Availability_status'] = True
                library[Book_id]['Borrow_by'] = ""
                library[Book_id]['Borrow_date'] = ""
                library[Book_id]['Return_date'] = ""

            else:
                print("❌ This book is not borrowed.")
        else:
            print("❌ Book Not Found")

    # -------------------- EXIT --------------------
    elif choice == '6':
        print("📚 Thank you for using the Library System. Visit again!")
        break

    else:
        print("❌ Invalid choice. Please select between 1-6.")
