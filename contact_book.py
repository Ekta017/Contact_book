contacts = {}


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }
    print("Contact added successfully!\n")


def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return

    print("\n--- Contact List ---")
    for name, info in contacts.items():
        print(f"Name: {name}, Phone: {info['phone']}")
    print()


def search_contact():
    key = input("Enter name or phone to search: ")

    found = False
    for name, info in contacts.items():
        if key == name or key == info["phone"]:
            print("\nContact Found:")
            print(f"Name: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}\n")
            found = True
            break

    if not found:
        print("Contact not found.\n")


def update_contact():
    name = input("Enter the name of contact to update: ")

    if name in contacts:
        print("Enter new details:")
        contacts[name]["phone"] = input("New phone: ")
        contacts[name]["email"] = input("New email: ")
        contacts[name]["address"] = input("New address: ")
        print("Contact updated successfully!\n")
    else:
        print("Contact not found.\n")


def delete_contact():
    name = input("Enter name of contact to delete: ")
    if name in contacts:
        contacts.pop(name)
        print("Contact deleted successfully!\n")
    else:
        print("Contact not found.\n")


def menu():
    while True:
        print("----- Contact Book -----")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Thank you for using Contact Book!")
            break
        else:
            print("Invalid choice. Try again.\n")

menu()
