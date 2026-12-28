from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import date

app = Flask(__name__)
app.secret_key = "spendwise-demo-key"  # Only for local classroom flash messages.

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "expenses.db"

CATEGORIES = ["Food", "Travel", "Shopping", "Education", "Bills", "Other"]


def get_db_connection():
    """Open a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Create the expenses table the first time the app runs."""
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                expense_date TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    """GET route: display the dashboard and saved expenses."""
    with get_db_connection() as connection:
        expenses = connection.execute(
            "SELECT * FROM expenses ORDER BY expense_date DESC, id DESC"
        ).fetchall()

        total = connection.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses"
        ).fetchone()[0]

        category_totals = connection.execute("""
            SELECT category, SUM(amount) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
        """).fetchall()

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        category_totals=category_totals,
        categories=CATEGORIES,
        today=date.today().isoformat()
    )


@app.route("/add", methods=["POST"])
def add_expense():
    """POST route: validate and save an expense submitted through the form."""
    title = request.form.get("title", "").strip()
    amount_text = request.form.get("amount", "").strip()
    category = request.form.get("category", "")
    expense_date = request.form.get("expense_date", "")

    if not title or not amount_text or not category or not expense_date:
        flash("Please fill in every field.", "error")
        return redirect(url_for("home"))

    try:
        amount = float(amount_text)
    except ValueError:
        flash("Amount must be a valid number.", "error")
        return redirect(url_for("home"))

    if amount <= 0:
        flash("Amount must be greater than zero.", "error")
        return redirect(url_for("home"))

    if category not in CATEGORIES:
        flash("Please select a valid category.", "error")
        return redirect(url_for("home"))

    with get_db_connection() as connection:
        connection.execute(
            """INSERT INTO expenses (title, amount, category, expense_date)
               VALUES (?, ?, ?, ?)""",
            (title, amount, category, expense_date)
        )

    flash("Expense added successfully!", "success")
    return redirect(url_for("home"))


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    """POST route: delete one expense using its ID."""
    with get_db_connection() as connection:
        connection.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    flash("Expense deleted.", "success")
    return redirect(url_for("home"))


@app.route("/about")
def about():
    """GET route: explain the purpose and features of SpendWise."""
    return render_template("about.html")


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
