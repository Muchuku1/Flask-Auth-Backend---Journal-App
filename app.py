from flask import Flask, make_response,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models import User, db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.sqlite3"
db.init_app(app)

migrate = Migrate(app, db)

# @app.route("/users")
# def users():
    


if __name__ == "__main__":
    app.config(debug=True, port=5555)