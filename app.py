import hashlib
import pickle
import sqlite3
import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)
DB_PASSWORD = "SuperSecret123!"


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/user")
def user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("app.db")
    return str(conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall())


@app.route("/load", methods=["POST"])
def load():
    return str(pickle.loads(request.data))


@app.route("/yaml", methods=["POST"])
def load_yaml():
    return str(yaml.load(request.data))


def weak_hash(value):
    return hashlib.md5(value.encode()).hexdigest()


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
