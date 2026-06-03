import json
import os
FILE_NAME = "contacts.json"
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)
def add_contact(contacts):
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })
    save_contacts(contacts)
    print("✅ Contact Added Successfully!")
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    print("\n----- Contact List -----")
    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("Name :", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])
def edit_contact(contacts):
    name = input("Enter contact name to edit: ")
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contact["phone"] = input("Enter New Phone Number: ")
            contact["email"] = input("Enter New Email: ")
            save_contacts(contacts)
            print("✅ Contact Updated Successfully!")
            return
    print("❌ Contact Not Found!")
def delete_contact(contacts):
    name = input("Enter contact name to delete: ")
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("✅ Contact Deleted Successfully!")
            return
    print("❌ Contact Not Found!")
contacts = load_contacts()
while True:
    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        view_contacts(contacts)
    elif choice == "3":
        edit_contact(contacts)
    elif choice == "4":
        delete_contact(contacts)
    elif choice == "5":
        print("👋 Exiting Program...")
        break
    else:
        print("❌ Invalid Choice! Try Again.")