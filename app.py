from flask import Flask, make_response,jsonify, request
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

class Home(Resource):
    def get(self):
        return make_response(jsonify({"message": "Welcome to API"}))


class Users(Resource):
    def get(self):
        users = User.query.all()

        if users is None:
            return {"message":"No users found"}

        result = UserSchema(many=True).dump(users)
        return make_response(jsonify(result), 200)

    def post(self):
        data = request.get_json()

        new_user = User(
            first_name = data["first_name"],
            last_name = data["last_name"],
            email = data["email"],
            age = data["age"]
        )
        db.session.add(new_user)
        db.session.commit()

        return  make_response(jsonify(UserSchema().dump(new_user)), 201)


api.add_resource(Home, "/", endpoint="/home")
api.add_resource(Users, "/users", )

if __name__ == "__main__":
    app.run(debug=True, port=5555)
