from flask import request,jsonify,Blueprint,session
from db import get_db
import sqlite3

pharmacy_bp=Blueprint('pharmacy',__name__)

#GET pharmacies
@pharmacy_bp.route("/pharmacies", methods=["GET"])
def get_pharmacies():
    db = get_db()
    pharmacies = db.execute("SELECT * FROM pharmacies").fetchall()

    return jsonify([dict(p) for p in pharmacies])

#ADD pharmacy
@pharmacy_bp.route("/pharmacies", methods=["POST"])
def add_pharmacy():

    if session.get("role") != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()

    name = data.get("name")
    location = data.get("location")
    
    if not name or not location:
        return jsonify({"error": "Name and location are required"}), 400

    try:
        db = get_db()

        db.execute(
            "INSERT INTO pharmacies (name, location) VALUES (?, ?)",
            (name, location),
        )

        db.commit()

        return jsonify({"message": "Pharmacy added"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Pharmacy with this name already exists"}), 400
    except Exception as e:
        print(f"Error in add_pharmacy: {e}")
        return jsonify({"error": str(e)}), 500

#UPDATE pharmacy
@pharmacy_bp.route("/pharmacies/<int:id>", methods=["PUT"])
def update_pharmacy(id):

    if session.get("role") != "admin":
        return jsonify({"error": "Unauthorized"}), 403
    
    if session.get("pharmacy_id") != id:
        return jsonify({"error": "You can update only your pharmacy"}), 403

    try:
        db = get_db()

        pharmacy = db.execute(
            "SELECT * FROM pharmacies WHERE id=?", (id,)
        ).fetchone()

        if not pharmacy:
            return jsonify({"error": "Pharmacy not found"}), 404

        data = request.get_json()

        db.execute(
            "UPDATE pharmacies SET name=?, location=? WHERE id=?",
            (data.get("name"), data.get("location"), id),
        )

        db.commit()

        return jsonify({"message": "Pharmacy updated"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Pharmacy with this name already exists"}), 400
    except Exception as e:
        print(f"Error in update_pharmacy: {e}")
        return jsonify({"error": str(e)}), 500

#DELETE pharmacy
@pharmacy_bp.route("/pharmacies/<int:id>", methods=["DELETE"])
def delete_pharmacy(id):

    if session.get("role") != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    # Admin can delete only THEIR pharmacy
    if session.get("pharmacy_id") != id:
        return jsonify({"error": "You can delete only your pharmacy"}), 403

    try:
        db = get_db()

        pharmacy = db.execute("SELECT * FROM pharmacies WHERE id=?", (id,)).fetchone()

        if not pharmacy:
            return jsonify({"error": "Pharmacy not found"}), 404

        db.execute("DELETE FROM pharmacies WHERE id=?", (id,))
        db.commit()

        return jsonify({"message": "Pharmacy deleted"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Cannot delete pharmacy: foreign key constraint"}), 400
    except Exception as e:
        print(f"Error in delete_pharmacy: {e}")
        return jsonify({"error": str(e)}), 500


