import os
import sqlite3
import subprocess
import pickle
import hashlib
from flask import Flask, request

app = Flask(__name__)

# 1. SECRETS (Gitleaks detect pannum)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz1234"
DB_PASSWORD = "SuperSecretPassword123!"

# 2. SAST - Hardcoded Secret & Weak Hash (Bandit + Semgrep)
app.secret_key = "hardcoded_flask_secret_key"

@app.route("/login")
def login():
    user = request.args.get("user", "")
    pwd = request.args.get("pwd", "")
    # Weak MD5 hash
    hashed = hashlib.md5(pwd.encode()).hexdigest()
    # SQL Injection
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{hashed}'"
    return str(conn.execute(query).fetchall())

# 3. SAST - Command Injection (Bandit + Semgrep)
@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    return subprocess.check_output(f"ping -c 1 {host}", shell=True)

# 4. SAST - Insecure Deserialization & Eval (Bandit + Semgrep)
@app.route("/load")
def load():
    data = request.data
    return str(pickle.loads(data))

@app.route("/calc")
def calc():
    expr = request.args.get("expr", "1+1")
    return str(eval(expr))
