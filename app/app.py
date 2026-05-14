from flask import Flask
import psycopg2
import os

app = Flask(__name__)

DB_HOST = os.getenv("POSTGRES_HOST")
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")

@app.route("/")
def home():
    return {
        "status": "online",
        "project": "cloud-devops-project"
    }

@app.route("/db")
def db_test():
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()

    cur.close()
    conn.close()

    return {
        "database": version[0]
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
