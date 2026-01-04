from flask import Flask, jsonify
import mysql.connector
import os

app = Flask(__name__)

DB_HOST = os.getenv("MYSQL_HOST", "localhost")
DB_USER = os.getenv("MYSQL_USER", "root")
DB_PASSWORD = os.getenv("MYSQL_PASSWORD", "root")
DB_NAME = os.getenv("MYSQL_DATABASE", "testdb")

def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

@app.route("/db-test")
def get_users():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT NOW()")
        result = cursor.fetchone()
        return jsonify({"message": "Połączono z bazą!", "server_time": str(result[0])})
    except Exception as e:
        return jsonify({"error": str(e)})
    finally:
        if cursor:
            cursor.close()
            conn.close()

@app.route("/")
def index():
    return jsonify({"message": "Backend działa!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
