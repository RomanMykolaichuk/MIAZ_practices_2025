import os
import psycopg2
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from flask import render_template

# Завантажуємо змінні з .env
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "practice5_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

# Ініціалізація Flask
app = Flask(__name__)
CORS(app)

# Підключення до БД
def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

# --- API ---

@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT expense_id, category, amount FROM expenses ORDER BY expense_id DESC;")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    data = [{"expense_id": r[0], "category": r[1], "amount": float(r[2])} for r in rows]
    return jsonify(data), 200


@app.route("/api/expenses", methods=["POST"])
def add_expense():
    payload = request.get_json()
    category = payload.get("category")
    amount = payload.get("amount")

    if not category or amount is None:
        return jsonify({"error": "category and amount are required"}), 400

    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO expenses (category, amount) VALUES (%s, %s) RETURNING expense_id;",
            (category, amount)
        )
        new_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({"expense_id": new_id, "category": category, "amount": amount}), 201


@app.route("/api/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE expense_id = %s RETURNING expense_id;", (expense_id,))
    deleted = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if deleted:
        return jsonify({"status": "deleted", "expense_id": expense_id}), 200
    else:
        return jsonify({"error": "not found"}), 404

@app.route("/")
def index():
    return render_template("index.html")

# --- Main ---
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
