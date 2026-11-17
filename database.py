"""SQLite storage for the fitness tracker: user accounts plus daily food and exercise logs."""

import sqlite3
from datetime import date

import bcrypt

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    username       TEXT    NOT NULL UNIQUE COLLATE NOCASE,
    password_hash  BLOB    NOT NULL,
    passcode_hash  BLOB    NOT NULL,
    age            INTEGER NOT NULL,
    bodyweight_kg  REAL    NOT NULL,
    calorie_goal   INTEGER NOT NULL,
    created_at     TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS food_logs (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    food_name  TEXT    NOT NULL,
    calories   INTEGER NOT NULL,
    logged_on  TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS exercise_logs (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id        INTEGER NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    exercise_name  TEXT    NOT NULL,
    logged_on      TEXT    NOT NULL
);
"""

EDITABLE_USER_COLUMNS = {"username", "age", "bodyweight_kg", "calorie_goal"}


def hash_secret(secret):
    return bcrypt.hashpw(secret.encode("utf-8"), bcrypt.gensalt())


def check_secret(secret, secret_hash):
    return bcrypt.checkpw(secret.encode("utf-8"), secret_hash)


class Database:
    def __init__(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row  # Lets rows be read by column name, e.g. user["username"]
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript(SCHEMA)
        self.conn.commit()

    def close(self):
        self.conn.close()

    # Users

    def username_taken(self, username, exclude_user_id=None):
        row = self.conn.execute(
            "SELECT id FROM users WHERE username = ? AND id IS NOT ?", (username, exclude_user_id)
        ).fetchone()
        return row is not None

    def create_user(self, username, password, passcode, age, bodyweight_kg, calorie_goal):
        with self.conn:
            cursor = self.conn.execute(
                "INSERT INTO users (username, password_hash, passcode_hash, age, bodyweight_kg, calorie_goal) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (username, hash_secret(password), hash_secret(passcode), age, bodyweight_kg, calorie_goal),
            )
        return cursor.lastrowid

    def get_user(self, user_id):
        return self.conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    def authenticate(self, username, password):
        """Return the user if the username and password match, otherwise None."""
        user = self.conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user and check_secret(password, user["password_hash"]):
            return user
        return None

    def authenticate_with_passcode(self, username, passcode):
        """Return the user if the username and recovery passcode match, otherwise None."""
        user = self.conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user and check_secret(passcode, user["passcode_hash"]):
            return user
        return None

    def update_user(self, user_id, **fields):
        unknown = set(fields) - EDITABLE_USER_COLUMNS
        if unknown:
            raise ValueError(f"Cannot update column(s): {', '.join(sorted(unknown))}")
        assignments = ", ".join(f"{column} = ?" for column in fields)
        with self.conn:
            self.conn.execute(f"UPDATE users SET {assignments} WHERE id = ?", (*fields.values(), user_id))

    # Daily logs

    def log_food(self, user_id, food_name, calories):
        with self.conn:
            self.conn.execute(
                "INSERT INTO food_logs (user_id, food_name, calories, logged_on) VALUES (?, ?, ?, ?)",
                (user_id, food_name, calories, date.today().isoformat()),
            )

    def log_exercise(self, user_id, exercise_name):
        with self.conn:
            self.conn.execute(
                "INSERT INTO exercise_logs (user_id, exercise_name, logged_on) VALUES (?, ?, ?)",
                (user_id, exercise_name, date.today().isoformat()),
            )

    def todays_summary(self, user_id):
        """Return (food_count, calories_eaten, exercise_count) for today."""
        today = date.today().isoformat()
        food_count, calories_eaten = self.conn.execute(
            "SELECT COUNT(*), COALESCE(SUM(calories), 0) FROM food_logs WHERE user_id = ? AND logged_on = ?",
            (user_id, today),
        ).fetchone()
        (exercise_count,) = self.conn.execute(
            "SELECT COUNT(*) FROM exercise_logs WHERE user_id = ? AND logged_on = ?", (user_id, today)
        ).fetchone()
        return food_count, calories_eaten, exercise_count
