import os
import time

def menu():
    os.system('clear')
    print("====================================")
    print("      MY LEARNING PANEL (V1)       ")
    print("====================================")
    print("1. List Storage Files")
    print("2. Create Test File")
    print("3. Check Location")
    print("4. Exit")
    print("====================================")

    choice = input("Select an option: ")

    if choice == '1':
        os.system('ls /sdcard')
        input("\nPress Enter to return...")
        menu()
    elif choice == '2':
        with open("test_file.txt", "w") as f:
            f.write("Success")
        print("\nFile 'test_file.txt' created!")
        input("\nPress Enter to return...")
        menu()
    elif choice == '3':
        os.system('pwd')
        input("\nPress Enter to return...")
        menu()
    elif choice == '4':
        exit()
    else:
        print("\nInvalid Option!")
        time.sleep(1)
        menu()

os.system('clear')
pswd = input("Enter Password: ")
if pswd == "1234":
    menu()
else:
    print("Wrong Password!")

