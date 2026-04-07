from flask import request,jsonify,Blueprint,session,render_template,redirect,url_for
from db import get_db
import re
import sqlite3

user_bp=Blueprint('users',__name__)

@user_bp.route("/register", methods=["POST",'GET'])
def add_user():
    if request.method == 'GET':
        return render_template("register.html")
    
    try:
        data = request.get_json()
        name = data.get("name")
        username = data.get("username")
        password = data.get("password")
        role = data.get("role")
        pharmacy_name = data.get("pharmacy_name")
        phone = data.get("phone")
        pharmacy_address = data.get("pharmacy_address")
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if not re.fullmatch(r"[A-Za-z0-9_]{4,20}", username):
            return jsonify({"error": "Username must be 4-20 characters and can contain only letters, numbers, and underscores"}), 400
        
        if role not in ["admin", "user"]:
            return jsonify({"error": "Invalid role"}), 400 

        # ---- Admin validation ----
        if role == "admin" and not (pharmacy_name and phone and pharmacy_address and latitude and longitude):
            return jsonify({"error": "Admin must have all pharmacy details"}), 400

        # ---- Normal user validation ----
        if role == "user":
            pharmacy_name = None   # Force NULL
            pharmacy_address=None
            phone = None
            pharmacy_address = None
            latitude = None 
            longitude = None

        db = get_db()
        
        # Only insert into pharmacies for admin users
        if role == "admin":
            db.execute("INSERT INTO pharmacies (name, address, phone, location, latitude, longitude) VALUES (?, ?, ?, ?, ?, ?)",
                       (pharmacy_name, pharmacy_address, phone, pharmacy_address, latitude, longitude))
            db.commit()
        user_id=db.execute(
            "INSERT INTO users (name, username, password, role, pharmacy_name) VALUES (?, ?, ?, ?, ?)",
            (name, username, password, role, pharmacy_name)).lastrowid
        db.commit()
        db.execute(
            "UPDATE users SET last_seen = CURRENT_TIMESTAMP WHERE id = ?",
            (user_id,))
        db.commit()

        user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        session["user_id"] = user["id"]
        session["name"] = user["name"]
        session["role"] = user["role"]
        session["last_seen"] = user["last_seen"]
        if user["role"] == "admin":
    
            pharmacy_name = user["pharmacy_name"] if "pharmacy_name" in user.keys() else None
            if pharmacy_name:
                ph = db.execute(
                    "SELECT id FROM pharmacies WHERE name = ?",
                    (pharmacy_name,),
                ).fetchone()
                session["pharmacy_id"] = ph["id"] if ph else None
        return jsonify({"message": "User created"}), 201
    except sqlite3.IntegrityError as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 400 

    except Exception as e:
        print(f"Error in register: {e}")
        return jsonify({"error": str(e)}), 500

#Login 
@user_bp.route("/login", methods=["POST",'GET'])
def login():
    if request.method == 'GET':
        return render_template("login.html")
    
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    db = get_db()

    user = db.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()

    if not user:
        return jsonify({"error": "Invalid username or password"}), 401

    session["user_id"] = user["id"]
    session["name"] = user["name"]
    session["role"] = user["role"]

    if user["role"] == "admin":
    
        pharmacy_name = user["pharmacy_name"] if "pharmacy_name" in user.keys() else None
        if pharmacy_name:
            ph = db.execute(
                "SELECT id FROM pharmacies WHERE name = ?",
                (pharmacy_name,),
            ).fetchone()
            session["pharmacy_id"] = ph["id"] if ph else None

    return jsonify({"message": "Login success", "name": user["name"]})

#Logout
@user_bp.route("/logout", methods=['GET', 'POST'])
def logout():
    # If called via JS (POST), return JSON so client can redirect.
    if request.method == 'POST':
        session.clear()
        return jsonify({"message": "Logged out"})

    # Fallback for direct GET navigation: server-side redirect.
    session.clear()
    return redirect(url_for('index'))

