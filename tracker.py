import sys
from commands import add, list as list_command, summary, search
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
        print("4. Search Expenses")
        print("5. Exit")

        choice = input("Select an option 1-5: ").strip()
        
        if choice == "1":
            add.run()
        elif choice == "2":
            list_command.run()
        elif choice == "3":
            summary.run()
        elif choice == "4":
            keyword = input("Enter keyword to search (leave blank for none): ").strip()
            category = input("Enter category to filter (leave blank for none): ").strip()
            start_date = input("Enter start date (YYYY-MM-DD, leave blank for none): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD, leave blank for none): ").strip()

            args = []
            if keyword:
                args += ["--keyword", keyword]
            if category:
                args += ["--category", category]
            if start_date:
                args += ["--start-date", start_date]
            if end_date:
                args += ["--end-date", end_date]
            sys.argv = [sys.argv[0]] + args    
            search.run()    
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid option. Kindly enter 1-5.")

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
    elif sys.argv[1] == "search":
        sys.argv = [sys.argv[0]] + sys.argv[2:]
        search.run()    
    else:
        print("Unknown command. Available commands:")
        print("  python tracker.py        - Interactive mode")
        print("  python tracker.py add    - Add expense")
        print("  python tracker.py list   - List expenses")
        print("  python tracker.py summary - Show summary")
        print("  python tracker.py search - Searches for expenses by keyword, category or date range")