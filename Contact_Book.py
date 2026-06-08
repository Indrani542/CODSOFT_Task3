contacts = []


def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Contact Added Successfully!")


def view_contacts():
    if not contacts:
        print("No contacts available.")
        return

    print("\n----- Contact List -----")
    for contact in contacts:
        print("------------------------")
        print("Name   :", contact["name"])
        print("Phone  :", contact["phone"])
        print("Email  :", contact["email"])
        print("Address:", contact["address"])


def search_contact():
    name = input("Enter name to search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("\nContact Found!")
            print("Name   :", contact["name"])
            print("Phone  :", contact["phone"])
            print("Email  :", contact["email"])
            print("Address:", contact["address"])
            return

    print("Contact not found.")


def update_contact():
    name = input("Enter contact name to update: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            print("Enter new details:")
            contact["phone"] = input("New Phone Number: ")
            contact["email"] = input("New Email: ")
            contact["address"] = input("New Address: ")

            print("Contact Updated Successfully!")
            return

    print("Contact not found.")


def delete_contact():
    name = input("Enter contact name to delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print("Contact Deleted Successfully!")
            return

    print("Contact not found.")


while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. View Contacts")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        search_contact()

    elif choice == "3":
        view_contacts()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please try again.")