from db.database import initialize_db, SessionLocal
from models.expense import Expense
from datetime import date


def seed_data():
    session = SessionLocal()
    demo_expenses = [
        Expense(name="Milk", category="Drinks", amount=60, date=date(2025, 7, 20), description=""),
        Expense(name="Sandals", category="Shoes", amount=200, date=date(2025, 7, 20), description=""),
        Expense(name="Gym set", category="Sports", amount=1000, date=date(2025, 7, 20), description=""),
        Expense(name="Bread", category="Food", amount=90, date=date(2025, 7, 18), description="Best bread quality!"),
        Expense(name="Boots", category="Shoes", amount=1500, date=date(2025, 6, 12), description="Brown leather ankle boots"),
    ]
    session.add_all(demo_expenses)
    session.commit()
    session.close()
    print("Demo data inserted.")


if __name__ == "__main__":
    initialize_db()
    seed_data()
    print("Database initialized successfully and seeded with demo data.")