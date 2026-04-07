from flask import Blueprint,request,jsonify,render_template
from db import get_db
import sqlite3
medicine_bp=Blueprint('medicine',__name__)

#GET medicine
@medicine_bp.route("/medicines", methods=["GET"])
def get_medicines():
    db = get_db()
    search = request.args.get("search")
    if search:
        medicines = db.execute(
            "SELECT * FROM medicines WHERE name LIKE ?",
            (f"%{search}%",)
        ).fetchall()
    else:
        medicines = db.execute(
            "SELECT * FROM medicines"
        ).fetchall()

    return jsonify([dict(m) for m in medicines])

#GET single medicine
@medicine_bp.route('/medicine/<int:id>',methods=['GET'])
def get_one_medicine(id):
    db=get_db()
    medicine=db.execute('SELECT * FROM medicines WHERE id=?',(id,)).fetchone()
    if not medicine:
        return jsonify({'error':'Medicine not found'}),404
    return jsonify(dict(medicine))

#ADD medicine
@medicine_bp.route('/add_medicine',methods=['POST','GET'])
def add_medicine():
    if request.method == 'GET':
        return render_template('medicine.html')
    data=request.get_json()
    name=data.get('name')
    desc=data.get('description')
    if not name:
        return jsonify({"error": "Name is required"}), 400
    
    try:
        db=get_db()
        db.execute('INSERT INTO medicines (name,description) VALUES (?,?)',(name,desc))
        db.commit()
        return jsonify({'message':'Medicine added'}),201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Medicine with this name already exists"}), 400
    except Exception as e:
        print(f"Error in add_medicine: {e}")
        return jsonify({"error": str(e)}), 500

#UPDATE medicine
@medicine_bp.route('/medicine/<int:id>',methods=['PUT'])
def update_medicine(id):
    data=request.get_json()
    name=data.get('name')
    desc=data.get('description')
    
    try:
        db=get_db()
        medicine = db.execute("SELECT * FROM medicines WHERE id = ?", (id,)).fetchone() 
        if not medicine:
            return jsonify({"error": "Medicine not found"}), 404
        db.execute('UPDATE medicines SET name=?, description=? WHERE id=?',(name,desc,id))
        db.commit()
        return jsonify({'message':'Medicine updated'})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Medicine with this name already exists"}), 400
    except Exception as e:
        print(f"Error in update_medicine: {e}")
        return jsonify({"error": str(e)}), 500

#DELETE medicine
@medicine_bp.route('/medicine/<int:id>',methods=['DELETE'])
def delete_medicine(id):
    try:
        db = get_db()
        medicine = db.execute("SELECT * FROM medicines WHERE id = ?", (id,)).fetchone()
        if not medicine:
            return jsonify({"error": "Medicine not found"}), 404
        db.execute("DELETE FROM medicines WHERE id = ?", (id,))
        db.commit()
        return jsonify({"message": "Medicine deleted"})
    except sqlite3.IntegrityError:
        return jsonify({"error": "Cannot delete medicine: foreign key constraint"}), 400
    except Exception as e:
        print(f"Error in delete_medicine: {e}")
        return jsonify({"error": str(e)}), 500