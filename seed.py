from app import app, db, bcrypt
from models import User, Journal

TEST_PASSWORD = "password123"

with app.app_context():
    Journal.query.delete()
    User.query.delete()
    db.session.commit()

    hashed_pw = bcrypt.generate_password_hash(TEST_PASSWORD).decode("utf-8")

    users_data = [
        {
            "first_name": "Alice",
            "last_name": "Mwangi",
            "email": "alice@example.com",
            "age": 24,
            "password_hash": hashed_pw,
        },
        {
            "first_name": "Brian",
            "last_name": "Otieno",
            "email": "brian@example.com",
            "age": 28,
            "password_hash": hashed_pw,
        },
        {
            "first_name": "Catherine",
            "last_name": "Wanjiku",
            "email": "catherine@example.com",
            "age": 22,
            "password_hash": hashed_pw,
        },
        {
            "first_name": "David",
            "last_name": "Kamau",
            "email": "david@example.com",
            "age": 31,
            "password_hash": hashed_pw,
        },
        {
            "first_name": "Grace",
            "last_name": "Njeri",
            "email": "grace@example.com",
            "age": 26,
            "password_hash": hashed_pw,
        },
    ]

    users = [User(**info) for info in users_data]
    db.session.add_all(users)
    db.session.commit()

    alice, brian = users[0], users[1]

    journals = [
        Journal(
            title="Alice's First Entry",
            description="Testing protected journal routes.",
            user_id=alice.id,
        ),
        Journal(
            title="Alice's Second Entry",
            description="Only Alice should see, edit, or delete this.",
            user_id=alice.id,
        ),
        Journal(
            title="Brian's Journal",
            description="Alice should get 403 if she tries to edit or delete this.",
            user_id=brian.id,
        ),
    ]

    db.session.add_all(journals)
    db.session.commit()

print("Seeding complete!")