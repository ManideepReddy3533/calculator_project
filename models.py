from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS

db = SQLAlchemy(app)



class Calculation(db.Model):
    __tablename__ = 'calculations'
    id = db.Column(db.Integer, primary_key=True)
    num1 = db.Column(db.Float, nullable=False)
    num2 = db.Column(db.Float, nullable=False)
    operation = db.Column(db.String(10), nullable=False)
    result = db.Column(db.Float, nullable=False)

if __name__ == '__main__':
     with app.app_context():
        # 1️⃣ Create tables
        db.create_all()
        print("✅ Tables created successfully in MySQL")

        # 2️⃣ Optional: insert a test record
        test_calc = Calculation(num1=5, num2=3, operation='add', result=8)
        db.session.add(test_calc)
        db.session.commit()
        print("✅ Test record inserted")

        # 3️⃣ Fetch all records to test
        calculations = Calculation.query.all()
        for c in calculations:
            print(c)
