import sys
from database import Database

def print_menu():
    print("\n--- Bottle CRUD CLI ---")
    print("1. Add Bottle")
    print("2. List All Bottles")
    print("3. Update Bottle")
    print("4. Delete Bottle")
    print("5. Exit")
    return input("Select an option: ")

def main():
    db = Database()
    if not db.conn:
        print("Could not initialize database. Please check your .env file and ensure Postgres is running.")
        sys.exit(1)

    while True:
        choice = print_menu()

        if choice == '1':
            name = input("Enter name: ")
            brand = input("Enter brand: ")
            try:
                capacity = int(input("Enter capacity (ml): "))
                bottle_id = db.add_bottle(name, brand, capacity)
                print(f"Success! Added bottle with ID: {bottle_id}")
            except ValueError:
                print("Invalid input for capacity. Please enter a number.")

        elif choice == '2':
            bottles = db.get_all_bottles()
            if not bottles:
                print("No bottles found.")
            else:
                print("\nID  | Name                 | Brand                | Capacity")
                print("-" * 60)
                for b in bottles:
                    print(f"{b[0]:<3} | {b[1]:<20} | {b[2]:<20} | {b[3]}ml")

        elif choice == '3':
            try:
                bottle_id = int(input("Enter Bottle ID to update: "))
                existing = db.get_bottle_by_id(bottle_id)
                if not existing:
                    print("Bottle not found.")
                    continue
                
                print(f"Current: {existing[1]} ({existing[2]}, {existing[3]}ml)")
                name = input("Enter new name (leave blank to skip): ")
                brand = input("Enter new brand (leave blank to skip): ")
                cap_input = input("Enter new capacity (ml) (leave blank to skip): ")
                
                capacity = int(cap_input) if cap_input else None
                
                if db.update_bottle(bottle_id, name or None, brand or None, capacity):
                    print("Update successful!")
                else:
                    print("No changes made.")
            except ValueError:
                print("Invalid input. IDs and capacity must be numbers.")

        elif choice == '4':
            try:
                bottle_id = int(input("Enter Bottle ID to delete: "))
                if db.delete_bottle(bottle_id):
                    print("Bottle deleted successfully.")
                else:
                    print("Bottle not found.")
            except ValueError:
                print("Invalid ID.")

        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()
