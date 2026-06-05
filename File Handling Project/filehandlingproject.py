import os
from unicodedata import category

def createfile(filename):
    try:
        with open(filename, 'w') as file:
            print(f"File named {filename} created successfully")
    except Exception as err:
        print(f"An Error as been occured as {err}")

def viewfile(filename):
    try:
        with open(filename, 'r') as file:
            print(f"File named {filename} opened successfully")
    except Exception as err:
        print(f"An Error as been occured as {err}")

def rewritefile(filename):
    try:
        with open(filename, 'w') as file:
            data = input("Enter the data to be written: ")
            file.write(data)
            print(f"File named {filename} rewritten successfully")
    except Exception as err:
        print(f"An Error as been occured as {err}")

def appendfile(filename):
    try:
        with open(filename, 'a') as file:
            category = input("Enter the category to add data for your file: ")
            amount = input("Enter the data to be added: ")
            file.write(f"{category} , {amount}\n")
            print(f"File named {filename} Appended successfully")
    except Exception as err:
        print(f"An Error as been occured as {err}")

def deletefile(filename):
    try:
        os.remove(filename)
        print(f"File named {filename} Deleted successfully")
    except Exception as err:
        print(f"An Error as been occured as {err}")

hp = input("Enter 'Hi' or 'hi' to access the program: ")
while hp == "Hi" or hp == 'hi':
    hp = input("Enter 'help' to access the program: ")
    if hp == "help":
        print("Enter 1 for Creating a file\nEnter 2 for Viewing a file\nEnter 3 for Rewriting a data for your file\nEnter 4 for Appending data for your file\nEnter 5 for Deleting a file\nEnter 6 for Exiting the program")

        choice = int(input("Enter your Choice: "))

        if choice == 1:
            filename = input("Enter the name of the file: ")
            createfile(filename)
        elif choice == 2:
            filename = input("Enter the name of the file: ")
            viewfile(filename)
        elif choice == 3:
            filename = input("Enter the name of the file: ")
            
            rewritefile(filename)
        elif choice == 4:
            filename = input("Enter the name of the file: ")
            appendfile(filename)
        elif choice == 5:
            filename = input("Enter the name of the file: ")
            deletefile(filename)
        elif choice == 6:
            print("Exiting program...")
            exit()
        else:
            print("Invalid choice")
    else:
        print("Enter Help to access the program")
        continue

