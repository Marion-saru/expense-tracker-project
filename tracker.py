import sys
from commands import add, list as list_command, summary
from db.database import initialize_db

def interactive_mode():
    """Run the interactive menu"""

    while True:
        print("\nPersonal Expense Tracker")
        print("------------------------")
        print("Main Menu")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Summary")
        print("4. Exit")

        choice = input("Select an option 1-4: ").strip()
        
        if choice == "1":
            add.run()
        elif choice == "2":
            list_command.run()
        elif choice == "3":
            summary.run()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid option. Kindly enter 1-4.")

if __name__ == "__main__":
    # Initialize database 
    initialize_db()
    
    if len(sys.argv) == 1:
        interactive_mode()
    elif sys.argv[1] == "add":
        add.run()
    elif sys.argv[1] == "list":
        import sys
        sys.argv = [sys.argv[0]] + sys.argv[2:]        
        list_command.run()
    elif sys.argv[1] == "summary":
        summary.run()
    else:
        print("Unknown command. Available commands:")
        print("  python tracker.py        - Interactive mode")
        print("  python tracker.py add    - Add expense")
        print("  python tracker.py list   - List expenses")
        print("  python tracker.py summary - Show summary")