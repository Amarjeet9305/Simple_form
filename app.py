from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# First, connect to MySQL server to create database and table if they don't exist
try:
    setup_db = mysql.connector.connect(
        host="localhost",
        user="root",
        password=""
    )
    setup_cursor = setup_db.cursor()
    setup_cursor.execute("CREATE DATABASE IF NOT EXISTS flask_db")
    setup_cursor.execute("USE flask_db")
    setup_cursor.execute("""
        CREATE TABLE IF NOT EXISTS admissions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL,
            phone VARCHAR(20) NOT NULL,
            course VARCHAR(100) NOT NULL
        )
    """)
    setup_db.commit()
    setup_cursor.close()
    setup_db.close()
except Exception as e:
    print(f"Error setting up database: {e}")

# Now establish the main connection to the created database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="flask_db"
)
cursor = db.cursor()

# Route: Home
@app.route('/')
def home():
    return render_template('register.html')

# Route: Register (Admission Submission)
@app.route('/register', methods=['POST'])
def register():
    # Retrieve admission details form data
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    course = request.form.get('course')

    # Insert into DB (no password logic)
    query = "INSERT INTO admissions (name, email, phone, course) VALUES (%s, %s, %s, %s)"
    values = (name, email, phone, course)

    cursor.execute(query, values)
    db.commit()

    return "Admission Registration Successful!"

if __name__ == '__main__':
    app.run(debug=True)