from flask import Flask, make_response,jsonify, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models import User, db, Journal
from schemas import UserSchema, JournalSchema
from flask_restful import Api, Resource
from config import bcrypt

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "some-super-secret-key"

db.init_app(app)

migrate = Migrate(app, db)

api = Api(app)

@app.before_request
def check_login_status():
    if request.endpoint == 'login' or request.endpoint == '/':
        return

    if request.endpoint == 'users' and request.method == 'POST':
        return

    if not session.get("user_id"):
        return {"error": "Unauthorized"}, 401

class Home(Resource):
    def get(self):
        return make_response(jsonify({"message": "Welcome to API"}))


class Users(Resource):
    def get(self):
        # if not session.get("user_id"):
        #     return {"error": "Unauthorized"}, 401        
        users = User.query.all()

        if users is None:
            return {"message":"No users found"}

        result = UserSchema(many=True).dump(users)
        return make_response(jsonify(result), 200)

    def post(self):
        data = request.get_json()

        hashed_password = bcrypt.generate_password_hash(data["password"]).decode("utf-8")

        new_user = User(
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            age=data["age"],
            password_hash=hashed_password,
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
        password = data.get("password")

        if not email or not password:
            return {"error": "Email and password are required"}, 400

        user = User.query.filter_by(email=email).first()

        if not user or not bcrypt.check_password_hash(user.password_hash, password):
            return {"error": "Invalid email or password"}, 401

        session.clear()
        session["user_id"] = user.id

        return {"message": f"Welcome, {user.first_name}"}, 200

class Logout(Resource):
    def delete(self):
        session.clear()

        return {"message": "Successfully logged out"}


class Me(Resource):
    def get(self):
        user_id = session.get("user_id")

        user = User.query.filter_by(id=user_id).first()

        if not user:
            return {"error": "No such user"}, 404

        return UserSchema().dump(user), 200


class Journals(Resource):
    def get(self):
        user_id = session.get("user_id")
        user = User.query.filter_by(id=user_id).first()

        if not user:
            return {"error": "No such user"}, 404
        
        user = User.query.filter_by(id=user_id).first()
        journals = user.journals
        if not journals:
            return {"error": "No journals yet"}, 404
        
        return JournalSchema(many=True).dump(journals), 200

    def post(self):
        data = request.get_json()
        
        if not data:
            return {"error": "No journal entry"}, 400
        
        journal = Journal(
            title = data["title"],
            description = data["description"],
            user_id = session.get("user_id")
        )

        db.session.add(journal)
        db.session.commit()

        return JournalSchema().dump(journal), 201

class JournalById(Resource):
    def patch(self, id):
        journal = Journal.query.filter_by(id=id).first()

        if not journal:
            return {"error": "Journal not found"}, 404

        if journal.user_id != session.get("user_id"):
            return {"error": "Forbidden"}, 403

        data = request.get_json()

        if "title" in data:
            journal.title = data["title"]
        if "description" in data:
            journal.description = data["description"]

        db.session.commit()

        return JournalSchema().dump(journal), 200

    
    def delete(self, id):
        journal = Journal.query.filter_by(id=id).first()

        if not journal:
            return {"error": "Journal not found"}, 404

        if journal.user_id != session.get("user_id"):
            return {"error": "Forbidden"}, 403

        db.session.delete(journal)
        db.session.commit()

        return {"message": "Journal deleted"}, 200

api.add_resource(Home, "/", endpoint="/")
api.add_resource(Users, "/users", endpoint="users")
api.add_resource(UserById, "/users/<int:id>")
api.add_resource(Login, "/login", endpoint = "login")
api.add_resource(Logout, "/logout", endpoint = "logout")
api.add_resource(Me, "/me")
api.add_resource(Journals, "/journals")
api.add_resource(JournalById, "/journals/<int:id>")

if __name__ == "__main__":
    app.run(debug=True, port=5555)

