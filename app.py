from flask import Flask, render_template, request, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "mystery_secret_key"

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE_DIR, "database.db")

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

# Utility function to get user by ID
def get_user_by_id(user_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()
    db.close()
    return user

# ---------------- LANDING ----------------
@app.route("/")
def landing():
    return render_template("landing.html")

# ---------------- EXPLORE ----------------
@app.route("/explore")
def explore():
    return render_template("explore.html")

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        
        if not all([username, email, password]):
            error = "All fields are required"
        else:
            try:
                db = get_db()
                cur = db.cursor()
                cur.execute(
                    "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                    (username, email, password)
                )
                db.commit()
                db.close()
                return redirect("/login?registered=true")
            except sqlite3.IntegrityError:
                error = "Username or email already exists"
                db.close()

    return render_template("register.html", error=error)

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        if not all([email, password]):
            error = "Email and password required"
        else:
            db = get_db()
            cur = db.cursor()
            cur.execute(
                "SELECT * FROM users WHERE email=? AND password=?",
                (email, password)
            )
            user = cur.fetchone()
            db.close()

            if user:
                session["user_id"] = user["id"]
                session["username"] = user["username"]
                return redirect("/home")
            else:
                error = "Invalid email or password"

    return render_template("login.html", error=error)

# ---------------- HOME ----------------
@app.route("/home")
def home():
    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM states")
    states = cur.fetchall()
    db.close()

    return render_template("home.html", states=states)

# ---------------- PLACES ----------------
@app.route("/places/<state>")
def places(state):
    if "user_id" not in session:
        return redirect("/login")
        
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM places WHERE state=?", (state,))
    places_list = cur.fetchall()
    db.close()

    return render_template("places.html", places=places_list, state=state)

# ---------------- PLACE DETAIL ----------------
@app.route("/place/<int:place_id>")
def place_detail(place_id):
    if "user_id" not in session:
        return redirect("/login")
        
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM places WHERE id=?", (place_id,))
    place = cur.fetchone()
    db.close()

    if not place:
        return redirect("/home")

    return render_template("place_detail.html", place=place)

# ---------------- PROFILE ----------------
@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect("/login")

    user = get_user_by_id(session["user_id"])
    return render_template("profile.html", user=user)

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
