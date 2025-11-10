"""
Task-03: Implement a Simple Contact Management System
Store and manage contact information with add, view, edit, and delete features.
"""

import json
import os

class ContactManager:
    """Manage contacts with persistent storage"""

    def __init__(self, filename='contacts.json'):
        self.filename = filename
        self.contacts = self.load_contacts()

    def load_contacts(self):
        """Load contacts from file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def save_contacts(self):
        """Save contacts to file"""
        with open(self.filename, 'w') as f:
            json.dump(self.contacts, f, indent=4)

    def add_contact(self):
        """Add a new contact"""
        print("\n" + "="*50)
        print("ADD NEW CONTACT")
        print("="*50)

        name = input("Enter contact name: ").strip()
        if name in self.contacts:
            print("Contact already exists!")
            return

        phone = input("Enter phone number: ").strip()
        email = input("Enter email address: ").strip()

        self.contacts[name] = {
            'phone': phone,
            'email': email
        }
        self.save_contacts()
        print(f"✅ Contact '{name}' added successfully!")

    def view_contacts(self):
        """View all contacts"""
        print("\n" + "="*50)
        print("ALL CONTACTS")
        print("="*50)

        if not self.contacts:
            print("No contacts found!")
            return

        for i, (name, info) in enumerate(self.contacts.items(), 1):
            print(f"\n{i}. {name}")
            print(f"   Phone: {info['phone']}")
            print(f"   Email: {info['email']}")

    def search_contact(self):
        """Search for a specific contact"""
        print("\n" + "="*50)
        print("SEARCH CONTACT")
        print("="*50)

        name = input("Enter contact name to search: ").strip()

        if name in self.contacts:
            info = self.contacts[name]
            print(f"\n📞 {name}")
            print(f"   Phone: {info['phone']}")
            print(f"   Email: {info['email']}")
        else:
            print(f"Contact '{name}' not found!")

    def edit_contact(self):
        """Edit an existing contact"""
        print("\n" + "="*50)
        print("EDIT CONTACT")
        print("="*50)

        name = input("Enter contact name to edit: ").strip()

        if name not in self.contacts:
            print(f"Contact '{name}' not found!")
            return

        print(f"\nEditing {name}")
        phone = input(f"Enter new phone number (current: {self.contacts[name]['phone']}): ").strip()
        email = input(f"Enter new email (current: {self.contacts[name]['email']}): ").strip()

        if phone:
            self.contacts[name]['phone'] = phone
        if email:
            self.contacts[name]['email'] = email

        self.save_contacts()
        print(f"✅ Contact '{name}' updated successfully!")

    def delete_contact(self):
        """Delete a contact"""
        print("\n" + "="*50)
        print("DELETE CONTACT")
        print("="*50)

        name = input("Enter contact name to delete: ").strip()

        if name not in self.contacts:
            print(f"Contact '{name}' not found!")
            return

        confirm = input(f"Are you sure you want to delete '{name}'? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            del self.contacts[name]
            self.save_contacts()
            print(f"✅ Contact '{name}' deleted successfully!")
        else:
            print("Deletion cancelled!")

    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*50)
        print("    CONTACT MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add New Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("="*50)

def main():
    """Main program loop"""
    manager = ContactManager()

    while True:
        manager.display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            manager.add_contact()
        elif choice == '2':
            manager.view_contacts()
        elif choice == '3':
            manager.search_contact()
        elif choice == '4':
            manager.edit_contact()
        elif choice == '5':
            manager.delete_contact()
        elif choice == '6':
            print("Thank you for using Contact Management System!")
            break
        else:
            print("Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()
