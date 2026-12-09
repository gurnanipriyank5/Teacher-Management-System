# Teacher Management System

A clean, responsive web application for managing teacher records built with **Python**, **Flask**, **MySQL**, **HTML**, **CSS**, and **JavaScript**. It provides a straightforward dashboard to add, view, edit, and delete teacher details with real-time flash notifications and MySQL persistence.

## Features

- **Add Teacher**: Create new teacher records (Full Name, Subject, and unique Email Address) with client-side validation.
- **View Teachers Directory**: Display all saved teachers in a clean, responsive table ordered from newest to oldest.
- **Update Teacher**: Edit any teacher's information directly from a modal popup without leaving the dashboard.
- **Delete Teacher**: Remove teacher records with a confirmation prompt to prevent accidental deletion.
- **Flash Notifications**: Success and error alerts that automatically dismiss after 4 seconds.
- **Environment-Based Configuration**: Database credentials and Flask secret keys are safely loaded from a `.env` file via `python-dotenv`.

## Technologies Used

- **Backend**: Python 3, Flask (`3.0.0`), `python-dotenv` (`1.2.4`)
- **Database**: MySQL, `mysql-connector-python` (`8.2.0`)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript, Jinja2 templates

## Project Folder Structure

```text
Teacher-Management-System/
├── app.py
├── requirements.txt
├── setup.sql
├── README.md
├── .env                # Local environment variables (excluded from Git)
├── .env.example        # Example environment configuration template
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── screenshots/        # Place application screenshots here
```

## Prerequisites

Before running this project locally, make sure you have:

- **Python 3.8+** installed
- **MySQL Server** installed and running locally
- **pip** (Python package manager)

## Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd "Teacher Management System"
```

### 2. Set up a Python virtual environment

Create and activate a virtual environment:

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the MySQL database

Run the SQL commands in `setup.sql` using your MySQL client (MySQL Workbench, terminal, etc.) to create the `teacher_db` database and `teachers` table:

```bash
mysql -u root -p < setup.sql
```

Or copy and run the contents of `setup.sql` inside your MySQL client:

```sql
CREATE DATABASE IF NOT EXISTS teacher_db;
USE teacher_db;

CREATE TABLE IF NOT EXISTS teachers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE
);
```

### 5. Configure environment variables (`.env`)

Copy `.env.example` to `.env`:

**macOS / Linux:**
```bash
cp .env.example .env
```

**Windows:**
```cmd
copy .env.example .env
```

Then open `.env` and fill in your local MySQL credentials and a secret key:

```env
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_HOST=127.0.0.1
DB_NAME=teacher_db
SECRET_KEY=your_secret_key_here
```

> **Note:** Never commit your `.env` file to GitHub. It is already listed in `.gitignore`.

## Running the Application

With your virtual environment activated and MySQL running, start the Flask development server:

```bash
python app.py
```

Open your browser and go to:

```text
http://127.0.0.1:5000
```

## CRUD Functionality Explained

| Operation | Route | HTTP Method | Description |
| :--- | :--- | :--- | :--- |
| **Read (View)** | `/` | `GET` | Connects to MySQL, fetches all rows from `teachers` (`ORDER BY id DESC`), and renders `templates/index.html`. |
| **Create (Add)** | `/add` | `POST` | Reads `name`, `subject`, and `email` from the Add Teacher form, inserts a new record into `teachers`, and flashes a status message. |
| **Update (Edit)** | `/update/<id>` | `POST` | Triggered by the Edit modal form; updates `name`, `subject`, and `email` for the selected teacher `id` and flashes a status message. |
| **Delete** | `/delete/<id>` | `POST` | Triggered after confirming the delete prompt; removes the teacher with the matching `id` from `teachers` and flashes a status message. |
