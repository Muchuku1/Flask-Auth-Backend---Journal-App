from flask import Flask, make_response,jsonify, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models import User, db
from schemas import UserSchema
from flask_restful import Api, Resource

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "some-super-secret-key"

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


class UserById(Resource):
    def get(self, id):
        user = User.query.get(id)

        if not user:
            return {"error": "No such ID"}, 404

        return UserSchema().dump(user), 200

class Login(Resource):
    def post(self):
        data = request.get_json()

        email = data.get("email")

        user = User.query.filter_by(email=email).first()

        if not user:
            return {"error": "No such user"}, 404

        session.clear()
        session["user_id"] = user.id

        return {"message":f"Welcome, {user.first_name}"}, 200


class Logout(Resource):
    def delete(self):
        session.clear()

        return {"message": "Successfully logged out"}


class Me(Resource):
    def get(self):
        user_id = session.get("user_id")

        user = User.query.get(user_id)

        if not user:
            return {"error": "No such user"}, 404

        return UserSchema().dump(user), 200



api.add_resource(Home, "/", endpoint="/home")
api.add_resource(Users, "/users", )
api.add_resource(UserById, "/users/<int:id>")
api.add_resource(Login, "/login")
api.add_resource(Logout, "/logout")
api.add_resource(Me, "/me")

if __name__ == "__main__":
    app.run(debug=True, port=5555)
