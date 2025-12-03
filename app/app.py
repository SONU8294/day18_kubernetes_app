from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    try:
        db = mysql.connector.connect(
            host="mysql-service",
            user="root",
            password="root",
            database="devopsdb"
        )
        cursor = db.cursor()
        cursor.execute("SELECT 'Kubernetes App Working!'")
        result = cursor.fetchone()
        return f"Message from DB: {result[0]}"
    except Exception as e:
        return f"Error: {e}"

app.run(host="0.0.0.0", port=5000)
