from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for session management

ACCESS_CODE = "Urumuri2025"  # <-- Set your access code here

# Initialize DB
def init_db():
    conn = sqlite3.connect("suggestions.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS suggestions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            suggestion TEXT,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    suggestion = request.form["suggestion"]
    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = sqlite3.connect("suggestions.db")
    c = conn.cursor()
    c.execute("INSERT INTO suggestions (name, suggestion, date) VALUES (?, ?, ?)",
              (name, suggestion, date))
    conn.commit()
    conn.close()

    return redirect("/")

# Access code page
@app.route("/access", methods=["GET", "POST"])
def access():
    if request.method == "POST":
        code = request.form.get("code")
        if code == ACCESS_CODE:
            session["access_granted"] = True
            return redirect(url_for("view_db"))
        else:
            return render_template("access.html", error="Incorrect code, try again.")
    return render_template("access.html", error=None)

@app.route("/db")
def view_db():
    if not session.get("access_granted"):
        return redirect(url_for("access"))

    conn = sqlite3.connect("suggestions.db")
    c = conn.cursor()
    c.execute("SELECT * FROM suggestions ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return render_template("db.html", suggestions=rows)

if __name__ == "__main__":
    app.run(debug=True)
