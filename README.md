# 💵Personal Expense Tracker(CLI-Based)

## Description
A command-line python application that allows users to log in their expenses, track them and summarize their spending using SQLAlchemy 

## 🚀Features
- `Add new expenses` with name, category, amount, date and description.
- `View a list of your expenses` with options to filter by either category or date.
- `Get spending summaries` like top category and totals.
- `Search for expenses` by keyword, category or date range.
- Operate the tracker in an interactive menu-driven mode or execute commands directly from the command line.
- Built with Python, SQLite, SQLAlchemy ORM, and Pipenv

## ⚙️Setup Instructions
**Dependencies:** Python 3.8+

1. Clone the repository:
```shell
git clone git@github.com:Moringa-SDF-PT10/expense-tracker-marion-maghanga.git
cd expense-tracker-marion-maghanga
```
2.  Install dependencies with Pipenv:
```
pipenv install
```
3. Initialize the database:
```
pipenv run init-db
```
***Note: This will create the SQLite database***

## 💻Usage
### Interactive Mode:
Start the tracker in interactive menu mode
```
pipenv run tracker
```
A menu will appear 
```
Peronal Expense Tracker
---------------------------

Main Menu
1. Add Expense
2. List Expenses
3. Summary
4. Exit
```
Select any of the given options

### Command Mode:
Run individual features directly from the command line:
- Add an expense
```
pipenv run add-expense
```

- List expenses (all or filter)
```
pipenv run list-expenses

pipenv run list-expenses --category shoes

pipenv run list-expenses -- date 2024-07-20

pipenv run list-expenses --category food --date 2024-07-20
```

- Summarize expenses
```
pipenv run summary
```

## 📷Sample output
Main Menu
![image1](./screenshots/image1.png)

Adding expense
![image3](./screenshots/image3.png)

Listing expenses
![image2](./screenshots/image2.png)

Summarizing expenses
![image4](./screenshots/image4.png)

Searching for expenses
![image5](./screenshots/image5.png)

## 📁Project Structure
```
expense-tracker-marion-maghanga/
├── Pipfile
├── Pipfile.lock
├── README.md
├── tracker.py
├── db/
│   └── database.py
├── models/
│   └── expense.py
├── commands/
│   ├── add.py
│   ├── list.py
│   ├── summary.py
│   └── utils.py
└── expenses.db
```

### 👩‍💻Author 
Marion Saru Maghanga

Goodbye! 😊