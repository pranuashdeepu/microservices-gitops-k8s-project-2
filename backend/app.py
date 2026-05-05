from flask import Flask, jsonify, request
import psycopg2
import os

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "postgres-service"),
        port=os.getenv("DB_PORT", 5432),
        database=os.getenv("DB_NAME", "appdb"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD")
    )

@app.route('/health')
def health():
    return jsonify({"service": "backend", "status": "healthy"})

@app.route('/users', methods=['GET'])
def get_users():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, name, email, role FROM users ORDER BY id;")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        users = [{"id": r[0], "name": r[1], "email": r[2], "role": r[3]} for r in rows]
        return jsonify({"users": users, "count": len(users)})
    except Exception as e:
        return jsonify({"error": str(e), "users": []}), 500

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (name, email, role) VALUES (%s, %s, %s) RETURNING id;",
            (data['name'], data['email'], data.get('role', 'user'))
        )
        new_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"id": new_id, "message": "User created"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
