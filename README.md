# Flask Auth Journal API

A Flask RESTful API for user registration, session-based login with `bcrypt` password hashing, and owner-scoped journal entries (`GET`, `POST`, `PATCH`, `DELETE`).

## Project Structure

* `app.py` — Flask app setup, session auth hook, and RESTful resources (`Home`, `Users`, `UserById`, `Login`, `Logout`, `Me`, `Journals`, `JournalById`)
* `models.py` — SQLAlchemy models (`User`, `Journal`)
* `schemas.py` — Marshmallow serialization schemas (`UserSchema`, `JournalSchema`)
* `seed.py` — Database seed script with sample users and journal entries
* `migrations/` — Flask-Migrate / Alembic database migrations
* `requirements.txt` — Python dependencies

## Setup Instructions

### 1. Create and Activate a Virtual Environment

From the project root directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

Install the project packages and `Flask-Bcrypt` for password hashing:

```bash
pip install -r requirements.txt
pip install Flask-Bcrypt
```

### 3. Initialize or Upgrade the Database

If you are starting fresh or resetting your local SQLite database (`instance/database.sqlite3`):

```bash
rm -f instance/database.sqlite3
flask db upgrade
```

### 4. Seed Sample Data

Populate the database with sample users and journal entries:

```bash
python seed.py
```

By default, seeded users use the password `password123` (for example, `alice@example.com` / `password123`).

### 5. Run the Server

Start the Flask development server on port `5555`:

```bash
python app.py
```

The API will be available at `http://127.0.0.1:5555`.

## API Endpoints Overview

* `GET /` — Welcome message (public)
* `POST /users` — Register a new user (public)
* `GET /users` — List users (requires login)
* `GET /users/<int:id>` — Get a user by ID (requires login)
* `POST /login` — Log in with `email` and `password` to start a session
* `DELETE /logout` — Clear the session and log out
* `GET /me` — Get the currently logged-in user
* `GET /journals` — List journals belonging to the logged-in user
* `POST /journals` — Create a new journal entry for the logged-in user
* `PATCH /journals/<int:id>` — Update an owned journal entry (`403` if owned by another user)
* `DELETE /journals/<int:id>` — Delete an owned journal entry (`403` if owned by another user)

## Testing Auth & Ownership

1. Send a `POST` request to `/login` with a valid `email` and `password`, making sure your API client persists cookies.
2. Call `GET /journals` or `POST /journals` to view or create your own entries.
3. Try `PATCH` or `DELETE` on a journal entry you own (`200`), then try on another user's journal entry (`403 Forbidden`).