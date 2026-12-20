from flask import Flask, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)
app.json.sort_keys = False
def get_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="Student_Info",   
        user="postgres",
        password="amish",
    )

@app.route("/Students")
def get_students():
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM Students;")
            rows = cur.fetchall()
        return jsonify(rows)
    finally:
        conn.close()
from flask import request

@app.route("/Students", methods=["POST"])
def add_student():
    data = request.get_json()
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                'INSERT INTO students ("Student ID", "Name", "Age", "Department", "GPA") '
                'VALUES (%s, %s, %s, %s, %s) RETURNING *;',
                (data["Student ID"], data["Name"], data["Age"],
                 data["Department"], data["GPA"]),
            )
            new_row = cur.fetchone()
        conn.commit()
        return jsonify(new_row), 201
    finally:
        conn.close()

if __name__ == "__main__":
    app.run(port=5000)
