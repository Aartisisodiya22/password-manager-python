from manager import save_password, get_password,view_all,delete_password
from utils import display_menu

while True:
    display_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        site = input("Website: ")
        password = input("Password: ")
        save_password(site, password)

    elif choice == "2":
        site = input("Website: ")
        get_password(site)
    elif choice == "3":
        view_all()
    elif choice == "4":
        delete_password(site)
    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")
