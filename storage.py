# storage.py
import os
import json

PASSWORD_FILE = "passwords.json"

def load_passwords():
    if os.path.exists(PASSWORD_FILE):
        with open(PASSWORD_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_passwords(data):
    with open(PASSWORD_FILE, "w") as f:
        json.dump(data, f, indent=2)
