import json
import os

FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_contacts(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contacts():
    contacts = load_contacts()
    
    name = input("Enter the Name: ")
    phone = input("Enter the Phone Number: ")
    email = input("Enter the Email: ")

    contact = {"name": name, "phone": phone, "email": email}

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact Added Successfully")

def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No Contacts Added Yet")
        return

    print("\n{:<5} {:<20} {:<15} {:<30}".format("No", "Name", "Phone", "Email"))
    print("-" * 70)

    for i, c in enumerate(contacts, 1):
        print("{:<5} {:<20} {:<15} {:<30}".format(i, c["name"], c["phone"], c["email"]))

def search_contacts():
    search = input("Enter the name to Search: ").lower()
    contacts = load_contacts()
    results = []

    for c in contacts:
        if search in c["name"].lower():
            results.append(c)

    if results:
        print("\n{:<5} {:<20} {:<15} {:<30}".format("No", "Name", "Phone", "Email"))
        print("-" * 70)

        for i, c in enumerate(results, 1):
            print("{:<5} {:<20} {:<15} {:<30}".format(i, c["name"], c["phone"], c["email"]))

    else:
        print("No Contact Found")

def delete_contact():
    contacts = load_contacts()

    if not contacts:
        print("No Contacts to Delete")
        return

    name_to_delete = input("Enter the Name to Delete: ").lower()

    new_contacts = []
    found = False

    for c in contacts:
        if c["name"].lower() == name_to_delete:
            found = True
        else:
            new_contacts.append(c)

    if found:
        save_contacts(new_contacts)
        print("Contact Deleted Successfully")
    else:
        print("No Contact Found with that Name")

while True:
    print("\n------------Phone Book Manager------------")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    print("------------------------------------------")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_contacts()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contacts()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        break
    else:
        print("Invalid Choice, Try Again")
