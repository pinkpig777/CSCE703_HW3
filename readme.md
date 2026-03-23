# OWASP Juice Shop - Vulnerable Login Clone

## Project Overview
This repository contains a deliberately vulnerable login system inspired by the OWASP Juice Shop, built to demonstrate the interaction between client-side validation and server-side vulnerabilities.

## Technologies Used
* **Frontend:** HTML, CSS, Vanilla JavaScript
* **Backend:** Python (Flask), SQLite

## Features & Security Flaws
* **Client-Side Validation:** JavaScript enforces non-empty fields, an `@` symbol in the email, and an 8-character password minimum to improve basic user experience.
* **Server-Side Vulnerability:** The Flask backend intentionally uses raw string concatenation for SQL queries, making the authentication logic completely susceptible to SQL Injection (SQLi) attacks.

## How to Run Locally
1. Ensure Python is installed on your machine.
2. Install Flask by running: `pip install flask`
3. Start the server by running: `python app.py`
4. Access the application in your browser at: `http://127.0.0.1:5000`

## Exploitation Note
The client-side validation can be bypassed by either modifying the SQL injection payload to satisfy the JavaScript conditions (e.g., injecting an `@` symbol like `a@a.com' OR '1'='1' -- `) or by actively stripping the JavaScript validation via browser developer tools before submission.
