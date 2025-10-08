from flask import Flask, render_template, request, redirect, url_for
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
from models import db, Calculation

# Create Flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS

# Initialize db with app
db.init_app(app)

# Ensure tables are created
with app.app_context():
    db.create_all()


# ------------------------
# Routes
# ------------------------

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get form data
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))
        operation = request.form.get("operation")
        
        # Perform calculation
        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            result = num1 / num2 if num2 != 0 else None
        else:
            result = None

        if result is not None:
            # Save to DB
            calc = Calculation(num1=num1, num2=num2, operation=operation, result=result)
            db.session.add(calc)
            db.session.commit()
        
        return redirect(url_for("index"))

    # GET request → show all calculations
    calculations = Calculation.query.order_by(Calculation.id.desc()).all()
    return render_template("index.html", calculations=calculations)


# ------------------------
# Run the app
# ------------------------
if __name__ == "__main__":
    app.run(debug=True)
