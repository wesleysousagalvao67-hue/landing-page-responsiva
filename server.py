from flask import Flask, jsonify
import requests

app = Flask(__name__)

TOKEN = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MTExMzIsImFjY291bnRJZCI6MTM3MDUsInVzZXJuYW1lIjoiamxlaXRlQGdkbXNlZWRzLmNvbSIsImlhdCI6MTcxMzEyMjQwOH0.yahYIwGj50YQRQWOm3FNKcCPXc7_gyhxzAt0wIQoTjY"
API_KEY = "zypaq5RfjY12QTxAwpJyv6uIK8XiqyiS1oUyX7Ah"

@app.route("/api")
def get_data():
    url = "https://prod-api.plugfield.com.br/data/hourly"
    headers = {
        "Authorization": TOKEN,
        "x-api-key": API_KEY
    }
    params = {
        "device": 2029,
        "begin": "16/11/2025 08",
        "end": "17/11/2025 08"
    }
    r = requests.get(url, headers=headers, params=params)
    return jsonify(r.json())

app.run(port=3000, debug=True)