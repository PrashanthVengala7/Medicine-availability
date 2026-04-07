from flask import Flask,render_template,request
from db import init_db,close_db
from routes.medicine_routes import medicine_bp
from routes.user_routes import user_bp
from routes.availability import availability_bp
from routes.pharmacy_routes import pharmacy_bp

app=Flask(__name__)
app.secret_key='SAY MY NAME!'

app.register_blueprint(medicine_bp)
app.register_blueprint(user_bp)
app.register_blueprint(availability_bp)
app.register_blueprint(pharmacy_bp)

app.teardown_appcontext(close_db)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/dashboard", methods=["GET"])
def dashboard():
    view=request.args.get('view')
    return render_template("dashboard.html",view=view)


if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True)
