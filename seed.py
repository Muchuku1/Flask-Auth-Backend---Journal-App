from faker import Faker
import random

from app import app, db
from models import User

fake = Faker()

with app.app_context():
  db.session.query(User).delete()
  db.session.commit()
  
  for _ in range(100):
    user = User(
          first_name = fake.first_name(),
          last_name = fake.last_name(),
          email = fake.unique.email(),
          age = random.randint(20, 60)
      )
    db.session.add(user)

  db.session.commit()