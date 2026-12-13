from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
db = SQLAlchemy()

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite3:///database.db"
db.init_app(app)

migrate = Migrate(app, db)

if __name__ == "__main__":
    app.config(debug=True, port=5555)