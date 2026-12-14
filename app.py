from flask import Flask, make_response,jsonify, 
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models import User, db
from schemas import UserSchema
from flask_restful import Api, Resource

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.sqlite3"
db.init_app(app)

migrate = Migrate(app, db)

api = Api(app)

@app.route("/")
def home():
    return {"message": "Welcome to API"}    

@app.route("/users", methods = ["GET"])
class Users(Resource):
    def get(self):
        users = User.query.all()

        if users is None:
            return {"message":"No users found"}

        result = UserSchema(many=True).dump(users)
        return make_response(jsonify(result)), 200


if __name__ == "__main__":
    app.run(debug=True, port=5555)