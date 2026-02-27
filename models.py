from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(100), nullable = False)
    lastname = db.Column(db.String(100), nullable = False)
    companyname = db.Column(db.String(100))
    age = db.Column(db.Integer)
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    zip = db.Column(db.String(100))
    email = db.Column(db.String(100))
    web = db.Column(db.String(100))

    def to_dict(self):
        return {
            "id": self.id,
            "firstname": self.firstname,
            "lastname": self.lastname,
            "companyname": self.companyname,
            "age": self.age,
            "city": self.city,
            "state": self.state,
            "zip": self.zip,
            "email": self.email,
            "web": self.web
        }