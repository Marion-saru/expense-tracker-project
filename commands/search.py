import argparse
from datetime import datetime
from db.database import SessionLocal
from models.expense import Expense
from tabulate import tabulate

def run():
    parser = argparse.ArgumentParser(description="Search expenses")
    parser.add_argument("--keyword", type=str, help="Search in name or description")
    parser.add_argument("--category", type=str, help="Filter by category")
    parser.add_argument("--start-date", type=str, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", type=str, help="End date (YYYY-MM-DD)")
    args = parser.parse_args()

    session = SessionLocal()
    try:
        query = session.query(Expense)
        if args.keyword:
            query = query.filter(
                (Expense.name.ilike(f"%{args.keyword}%")) |
                (Expense.description.ilike(f"%{args.keyword}%"))
            )
        if args.category:
            query = query.filter(Expense.category.ilike(f"%{args.category}%"))
        if args.start_date:
            try:
                start = datetime.strptime(args.start_date, "%Y-%m-%d").date()
                query = query.filter(Expense.date >= start)
            except ValueError:
                print("Invalid start date format.")
        if args.end_date:
            try:
                end = datetime.strptime(args.end_date, "%Y-%m-%d").date()
                query = query.filter(Expense.date <= end)
            except ValueError:
                print("Invalid end date format.")

        expenses = query.order_by(Expense.date.desc()).all()
        if not expenses:
            print("No expenses found.")
            return

        table_data = [
            [e.id, e.name, e.category, f"Ksh {e.amount:.2f}", 
             e.date.strftime("%Y-%m-%d"), e.description or ""]
            for e in expenses
        ]
        print(tabulate(
            table_data, 
            headers=["ID", "Name", "Category", "Amount", "Date", "Description"],
            tablefmt="grid"
        ))
    finally:
        session.close()