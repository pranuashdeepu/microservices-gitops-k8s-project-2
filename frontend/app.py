from flask import Flask, render_template, jsonify
import requests
import os

app = Flask(__name__)

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend-service:5001")

@app.route('/')
def index():
    return render_template('index.html', backend_url=BACKEND_URL)

@app.route('/health')
def health():
    return jsonify({"service": "frontend", "status": "healthy"})

@app.route('/api/users')
def get_users():
    try:
        resp = requests.get(f"{BACKEND_URL}/users", timeout=5)
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
