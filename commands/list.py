import argparse
from datetime import datetime
from db.database import SessionLocal  
from models.expense import Expense    
from tabulate import tabulate

def run():
    
    parser = argparse.ArgumentParser(description="List expenses")
    parser.add_argument("--category", type=str, help="Filter by category")
    parser.add_argument("--date", type=str, help="Filter by date (YYYY-MM-DD)")
    args = parser.parse_args()

    session = SessionLocal()
    try:
        print("\nList Expenses")
        print("--------------")
        
        category = args.category if args.category is not None else input("Filter by category (If left blank no category filter will be applied)): ").strip()
        date_str = args.date if args.date is not None else input("Filter by date (YYYY-MM-DD, If left blank no date filter will be applied ): ").strip()
        
        query = session.query(Expense)
        
        # filtering by category
        if category:
            query = query.filter(Expense.category.ilike(f"%{category}%"))
        
        # filtering by date
        if date_str:
            try:
                date = datetime.strptime(date_str, "%Y-%m-%d").date()
                query = query.filter(Expense.date == date)
            except ValueError:
                print("Invalid date format. Showing all expenses.")
        
        expenses = query.order_by(Expense.date.desc()).all()
        
        if not expenses:
            print("No expenses found.")
            return
        
        table_data = [
            [e.id, e.name, e.category, f"Ksh {e.amount:.2f}", 
             e.date.strftime("%Y-%m-%d"), e.description or ""]
            for e in expenses
        ]
        
        # data table
        print(tabulate(
            table_data, 
            headers=["ID", "Name", "Category", "Amount", "Date", "Description"],
            tablefmt="grid"
        ))
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        session.close()