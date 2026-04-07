from flask import request,jsonify,Blueprint,session
from db import get_db
import sqlite3

availability_bp=Blueprint('availability',__name__)

#UPDATE stock
@availability_bp.route("/availability", methods=["POST"])
def update_stock():

    if session.get("role") != "admin":
        return jsonify({"error": "Only admins allowed"}), 403

    data = request.get_json()

    medicine_id = data.get("medicine_id")
    quantity = data.get("quantity")

    pharmacy_id = session.get("pharmacy_id")

    try:
        db = get_db()

        existing = db.execute(
            """SELECT * FROM availability
               WHERE medicine_id=? AND pharmacy_id=?""",
            (medicine_id, pharmacy_id),
        ).fetchone()

        if existing:
            db.execute(
                """UPDATE availability
                   SET quantity=?
                   WHERE medicine_id=? AND pharmacy_id=?""",
                (quantity, medicine_id, pharmacy_id),
            )
        else:
            db.execute(
                """INSERT INTO availability
                   (medicine_id, pharmacy_id, quantity)
                   VALUES (?, ?, ?)""",
                (medicine_id, pharmacy_id, quantity),
            )

        db.commit()

        return jsonify({"message": "Stock updated"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Invalid medicine or pharmacy ID"}), 400
    except Exception as e:
        print(f"Error in update_stock: {e}")
        return jsonify({"error": str(e)}), 500
#CHECK available
@availability_bp.route("/availability/medicine/<int:id>", methods=["GET"])
def availability_by_medicine(id):

    db = get_db()

    rows = db.execute(
        """
        SELECT pharmacies.name AS pharmacy,
               pharmacies.location,
               availability.quantity
        FROM availability
        JOIN pharmacies ON availability.pharmacy_id = pharmacies.id
        WHERE availability.medicine_id = ?
        """,
        (id,),
    ).fetchall()

    return jsonify([dict(r) for r in rows])


