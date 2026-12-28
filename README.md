# SpendWise – Personal Expense Tracker

A simple and user-friendly personal expense tracking web application built using **Python Flask and SQLite**. SpendWise allows users to record daily expenses, organize them by category, monitor total expenditure, and manage their expense records through a clean web interface.

**Developed as a **Flask Mini Project** under the Unlox learning program.**

##

---

## ✨ Features

- **Add Expenses:** Record expenses with a title, amount, category, and date.
- **View Expenses:** Display saved expense records on the dashboard.
- **Delete Expenses:** Remove individual expense records.
- **Expense Summary:** Automatically calculate total expenditure.
- **Category-wise Breakdown:** Organize expenses into categories for easier tracking.
- **Input Validation:** Handle empty and invalid form submissions with friendly error messages.
- **Persistent Storage:** Store expense records locally using SQLite.
- **About Page:** Provides information about the application.

---

## 🛠️ Technologies Used

| Technology | Purpose                |
| ---------- | ---------------------- |
| Python     | Core application logic |
| Flask      | Backend web framework  |
| SQLite     | Local database         |
| HTML       | Web page structure     |
| CSS        | Interface styling      |

---

## 📂 Project Structure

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

The SQLite database is created automatically when the application runs.

---

## ⚙️ Installation & Setup

Follow these steps to run SpendWise locally.

### 1. Clone the Repository

```bash
git clone https://github.com/aryan-chirag/SpendWise-Flask-Minor-Project.git
```

### 2. Open the Project Directory

```bash
cd SpendWise-Flask-Minor-Project
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

---

## 🔗 Application Routes

The application uses Flask routing and HTTP methods to handle user requests.

| Route                      | HTTP Method | Description                           |
| -------------------------- | ----------- | ------------------------------------- |
| `/`                        | GET         | Displays the main expense dashboard.  |
| `/add`                     | POST        | Processes and saves a new expense.    |
| `/delete/<int:expense_id>` | POST        | Deletes an expense using its ID.      |
| `/about`                   | GET         | Displays information about SpendWise. |

---

## 🗄️ Database

SpendWise uses **SQLite** for local data storage.

Expense records are stored in a database table and retrieved when the dashboard is loaded. This allows previously added expenses to remain available after restarting the application.

No separate database server is required.

---

## 🧪 Testing

The application can be tested using the following scenarios:

| Test Case                  | Expected Result                             |
| -------------------------- | ------------------------------------------- |
| Add a valid expense        | Expense is saved and displayed.             |
| Submit an empty form       | Friendly validation message appears.        |
| Enter an invalid amount    | Invalid input is rejected.                  |
| Delete an existing expense | Selected expense is removed.                |
| Open the About page        | Project information is displayed.           |
| Restart the application    | Previously saved expenses remain available. |

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Building web applications using Python Flask.
- Understanding Flask routes and HTTP GET/POST methods.
- Processing HTML form submissions.
- Implementing basic input validation.
- Connecting a Flask application to an SQLite database.
- Performing database operations.
- Organizing a web application using templates and static files.
- Using Git and GitHub for version control and project documentation.

---

## 📄 Project Information

**Project:** SpendWise – Personal Expense Tracker
**Project Type:** Flask Mini Project
**Framework:** Python Flask
**Database:** SQLite
**Developer:** Aryan Chirag

---

*Built as a learning project to apply fundamental concepts of Python Flask and web application development.*
