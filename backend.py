from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # ← libera CORS automaticamente

API_URL = "https://prod-api.plugfield.com.br/data/hourly"
AUTH = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MTExMzIsImFjY291bnRJZCI6MTM3MDUsInVzZXJuYW1lIjoiamxlaXRlQGdkbXNlZWRzLmNvbSIsImlhdCI6MTcxMzEyMjQwOH0.yahYIwGj50YQRQWOm3FNKcCPXc7_gyhxzAt0wIQoTjY"
API_KEY = "zypaq5RfjY12QTxAwpJyv6uIK8XiqyiS1oUyX7Ah"

@app.route("/")
def homepage():
    return send_from_directory("static", "index.html")

@app.route("/api/dados")
def pegar_dados():
    params = {
        "device": "2029",
        "begin": "16/11/2025 08",
        "end": "17/11/2025 08"
    }

    headers = {
        "Authorization": AUTH,
        "x-api-key": API_KEY
    }

    r = requests.get(API_URL, params=params, headers=headers)
    return jsonify(r.json())

if __name__ == "__main__":
    app.run(debug=True)
