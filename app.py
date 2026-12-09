import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector

load_dotenv()

app = Flask(__name__)

# Secret key
secret_key = os.getenv("SECRET_KEY")

if not secret_key:
    raise RuntimeError("SECRET_KEY is missing from environment variables.")

app.secret_key = secret_key

# Database configuration
db_config = {
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'host': os.getenv('DB_HOST', '127.0.0.1'),
    'port': int(os.getenv('DB_PORT') or '3306'),
    'database': os.getenv('DB_NAME', 'teacher_db')
}

def get_db_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

@app.route('/')
def index():
    conn = get_db_connection()
    if conn is None:
        return "Database connection failed. Did you create the database 'teacher_db' and check your MySQL credentials?", 500
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM teachers ORDER BY id DESC")
    teachers = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', teachers=teachers)

@app.route('/add', methods=['POST'])
def add_teacher():
    name = request.form['name']
    subject = request.form['subject']
    email = request.form['email']
    
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO teachers (name, subject, email) VALUES (%s, %s, %s)", (name, subject, email))
            conn.commit()
            flash('Teacher added successfully!', 'success')
        except mysql.connector.Error as err:
            flash(f'Error adding teacher: {err}', 'error')
        finally:
            cursor.close()
            conn.close()
            
    return redirect(url_for('index'))

@app.route('/update/<int:id>', methods=['POST'])
def update_teacher(id):
    name = request.form['name']
    subject = request.form['subject']
    email = request.form['email']
    
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE teachers SET name=%s, subject=%s, email=%s WHERE id=%s", (name, subject, email, id))
            conn.commit()
            flash('Teacher updated successfully!', 'success')
        except mysql.connector.Error as err:
            flash(f'Error updating teacher: {err}', 'error')
        finally:
            cursor.close()
            conn.close()
            
    return redirect(url_for('index'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete_teacher(id):
    conn = get_db_connection()
    if conn:git status
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM teachers WHERE id=%s", (id,))
            conn.commit()
            flash('Teacher deleted successfully!', 'success')
        except mysql.connector.Error as err:
            flash(f'Error deleting teacher: {err}', 'error')
        finally:
            cursor.close()
            conn.close()
            
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=False)
