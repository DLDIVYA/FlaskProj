from models import db
from routes import user_routes
from flask import Flask
from flask import Config
import os

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "users.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

print("DB URI: ", app.config.get("SQLALCHEMY_DATABASE_URI"))



db.init_app(app)

app.register_blueprint(user_routes)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)