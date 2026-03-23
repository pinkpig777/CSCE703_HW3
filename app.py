from flask import Flask, request, send_file
import sqlite3
import os

app = Flask(__name__)

# Initialize a dummy database for the assignment


def init_db():
    # Connect to a local SQLite database file (creates it if it doesn't exist)
    conn = sqlite3.connect('juice_shop.db')
    c = conn.cursor()

    # Create a users table
    c.execute(
        'CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT, password TEXT, role TEXT)')
    c.execute('DELETE FROM users')  # Clear old data on restart

    # Insert a dummy admin user (This is who you will hack into!)
    c.execute("INSERT INTO users (email, password, role) VALUES ('admin@juice-sh.op', 'superSecretAdminPass123!', 'Administrator')")

    conn.commit()
    conn.close()

# Route to serve your HTML front-end


@app.route('/')
def serve_index():
    return send_file('index.html')

# Route to handle the form submission


@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email', '')
    password = request.form.get('password', '')

    conn = sqlite3.connect('juice_shop.db')
    c = conn.cursor()

    # ==========================================================
    # DELIBERATELY VULNERABLE SQL QUERY (For Part 3 Exploitation)
    # It directly concatenates user input into the SQL string.
    # ==========================================================
    query = f"SELECT * FROM users WHERE email = '{email}' AND password = '{password}'"

    try:
        c.execute(query)
        user = c.fetchone()  # Fetch the first matching row
        conn.close()

        if user:
            # If a user is found (either by valid login or SQLi bypass)
            return f"""
                <h1 style="color: green;">Login Successful!</h1>
                <h2>Welcome, {user[1]}</h2>
                <p>Your privilege level is: <strong>{user[3]}</strong></p>
            """
        else:
            return '<h1 style="color: red;">Login Failed!</h1><p>Invalid email or password.</p><a href="/">Try again</a>'

    except Exception as e:
        # If the SQL syntax gets messed up by a bad payload, show the error
        return f"<h1>Database Error</h1><p>The query failed: {e}</p><a href='/'>Try again</a>"


if __name__ == '__main__':
    init_db()
    print("Database initialized. Starting server...")
    app.run(debug=True)
