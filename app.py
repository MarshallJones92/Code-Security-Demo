#!/usr/bin/env python3
import os
import sqlite3
import subprocess
import boto3
from flask import Flask, request, render_template_string, redirect, session, send_file
from werkzeug.utils import secure_filename
import hashlib

app = Flask(__name__)

# Vulnerability: Hardcoded Secret Key
app.secret_key = 'super_secret_key_123'

# Vulnerability: Hardcoded AWS Credentials
AWS_ACCESS_KEY = 'AKIAIOSFODNN7EXAMPLE'
AWS_SECRET_KEY = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
os.environ['AWS_ACCESS_KEY_ID'] = AWS_ACCESS_KEY
os.environ['AWS_SECRET_ACCESS_KEY'] = AWS_SECRET_KEY

# Initialize database with vulnerable setup
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users 
                     (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS files 
                     (id INTEGER PRIMARY KEY, filename TEXT, user_id INTEGER)''')
    # Vulnerability: Plaintext Password Storage
    cursor.execute("INSERT OR IGNORE INTO users VALUES (1, 'admin', 'password123', 'admin')")
    cursor.execute("INSERT OR IGNORE INTO users VALUES (2, 'user', 'user123', 'user')")
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return '''
    <h1>Vulnerable Flask App - Security Training</h1>
    <a href="/login">Login</a> | 
    <a href="/search">Search</a> | 
    <a href="/upload">Upload</a> | 
    <a href="/redirect">Redirect</a> |
    <a href="/files">Files</a> |
    <a href="/admin">Admin</a>
    '''

# Vulnerability: SQL Injection
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Vulnerable SQL query
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cursor.execute(query)
        user = cursor.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['role'] = user[3]
            return f"Welcome {user[1]}!"
        return "Invalid credentials"
    
    return '''
    <form method="post">
        Username: <input name="username"><br>
        Password: <input name="password" type="password"><br>
        <input type="submit" value="Login">
    </form>
    '''

# Vulnerability: Cross-Site Scripting (XSS)
@app.route('/search')
def search():
    query = request.args.get('q', '')
    # Vulnerable template rendering
    template = f'''
    <h2>Search Results for: {query}</h2>
    <form>
        <input name="q" value="{query}">
        <input type="submit" value="Search">
    </form>
    '''
    return render_template_string(template)

# Vulnerability: Insecure File Upload
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            # No validation on file type or content
            filename = file.filename
            file.save(f'uploads/{filename}')
            return f"File {filename} uploaded successfully!"
    
    return '''
    <form method="post" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="Upload">
    </form>
    '''

# Vulnerability: Insecure Direct Object Reference (IDOR)
@app.route('/files/<int:file_id>')
def get_file(file_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT filename FROM files WHERE id=?", (file_id,))
    file_record = cursor.fetchone()
    conn.close()
    
    if file_record:
        return send_file(f'uploads/{file_record[0]}')
    return "File not found"

# Vulnerability: Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host', 'localhost')
    # Vulnerable command execution
    result = subprocess.run(f'ping -c 1 {host}', shell=True, capture_output=True, text=True)
    return f'<pre>{result.stdout}</pre>'

# Vulnerability: Weak Authentication & Information Disclosure
@app.route('/admin')
def admin():
    if 'role' in session and session['role'] == 'admin':
        # Information disclosure
        return f'''
        <h2>Admin Panel</h2>
        <p>AWS Access Key: {AWS_ACCESS_KEY}</p>
        <p>Database Password: db_password_123</p>
        <p>Secret Key: {app.secret_key}</p>
        '''
    return "Access denied"

# Vulnerability: Unvalidated Redirects
@app.route('/redirect')
def redirect_user():
    url = request.args.get('url', '/')
    return redirect(url)

# AWS Misconfiguration Examples
@app.route('/aws-config')
def aws_config():
    if 'role' in session and session['role'] == 'admin':
        return '''
        <h2>AWS Configuration Issues</h2>
        <p>S3 Bucket: public-bucket-example (publicly readable)</p>
        <p>RDS Instance: publicly accessible</p>
        <p>Security Group: 0.0.0.0/0 on port 22</p>
        '''
    return "Access denied"

if __name__ == '__main__':
    os.makedirs('uploads', exist_ok=True)
    init_db()
    # Vulnerability: Debug mode in production
    app.run(debug=True, host='0.0.0.0', port=5000)
