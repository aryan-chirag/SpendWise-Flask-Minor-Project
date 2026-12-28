# SpendWise – Personal Expense Tracker

SpendWise is a beginner-friendly expense tracker built with Python and Flask. It allows a user to add, view and delete expenses, see total spending, and view category-wise totals.

## Features
- Add expenses with a name, amount, category and date.
- View recorded expenses.
- Calculate total spending.
- Display category-wise spending.
- Delete an expense.
- Validate form input and show friendly messages.
- Store data locally in an SQLite database.

## Requirements
- Python 3.9 or newer
- pip

## Run the project

1. Open a terminal in the project folder.
2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate it on Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `venv\Scripts\python.exe -m pip install -r requirements.txt` and then `venv\Scripts\python.exe app.py`.

4. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

The SQLite database file (`expenses.db`) is created automatically when the application starts.

## Main routes

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Displays the dashboard and expenses |
| `/add` | POST | Validates and saves a submitted expense |
| `/delete/<expense_id>` | POST | Deletes an expense |
| `/about` | GET | Displays project information |

## Validation
The application checks that all fields are provided, the amount is numeric and greater than zero, and the selected category is valid. Friendly messages are displayed when validation fails.

## Project structure

```text
SpendWise-Flask-Minor-Project/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── about.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── dashboard.png
    ├── expense_added.png
    ├── category_breakdown.png
    ├── validation.png
    ├── validation_2.png
    └── about.png
    

```

## Note
This is a local educational mini project, not a production financial application.
