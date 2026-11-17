# Fitness Tracker NEA 2024
# A-Level Computer Science Non-Exam Assessment. Run with:  python main.py

import random  # Needed for retrieving a random quote
import sqlite3
import tkinter as tk  # Needed for the GUI
from pathlib import Path
from time import strftime, time  # Needed for the clock and login attempt tracking
from tkinter import messagebox  # Needed for the error messages

from database import Database

# File paths (resolved from this file, so the app runs from any working directory)
BASE_DIR = Path(__file__).resolve().parent
ICONS_DIR = BASE_DIR / "assets" / "icons"
QUOTES_PATH = BASE_DIR / "assets" / "motivational_quotes.txt"
DATABASE_PATH = BASE_DIR / "data" / "fitness_tracker.db"

# Validation limits (OBJECTIVE 1.2)
USERNAME_LENGTH = (4, 10)
PASSWORD_LENGTH = (8, 128)
PASSWORD_MAX_BYTES = 72  # bcrypt cannot hash anything longer
AGE_RANGE = (16, 150)
BODYWEIGHT_RANGE = (30, 150)
CALORIE_GOAL_RANGE = (1500, 10000)
FOOD_CALORIES_RANGE = (1, 10000)
ITEM_NAME_LENGTH = (3, 20)
PASSCODE_LENGTH = 6

# Login protection (OBJECTIVE 1.3)
MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_SECONDS = 3600

# Colours and fonts
BG_COLOUR = "#52a6de"
HEADING_COLOUR = "navy"
TEXT_COLOUR = "white"
FONTS = {
    "title": ("Helvetica", 26, "bold"),
    "heading": ("Helvetica", 20, "bold"),
    "subheading": ("Arial", 16, "bold"),
    "body": ("Arial", 13, "bold"),
    "small": ("Arial", 11, "bold"),
}

DEFAULT_QUOTE = "Keep going - every workout counts!"


# Validation helpers - each one raises ValueError with a message that is shown to the user

def check_length(value, limits, field):
    low, high = limits
    if not low <= len(value) <= high:
        raise ValueError(f"{field} must be between {low} and {high} characters long.")


def parse_number(value, limits, field, number_type=int, unit=""):
    low, high = limits
    try:
        number = number_type(value)
    except ValueError:
        raise ValueError(f"Please enter a valid number for {field.lower()}.") from None
    if not low <= number <= high:  # Written this way so "nan" is also rejected
        raise ValueError(f"{field} must be between {low} and {high}{unit}.")
    return number


def validate_password(password, username):
    check_length(password, PASSWORD_LENGTH, "Password")
    if len(password.encode("utf-8")) > PASSWORD_MAX_BYTES:
        raise ValueError(f"Password must not exceed {PASSWORD_MAX_BYTES} bytes.")
    if password.lower() == username.lower():
        raise ValueError("Password cannot be the same as the username.")


def load_quotes(path):  # OBJECTIVE 2.4
    try:
        with open(path, encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except OSError:
        return []


class FitnessTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Fitness Tracker")
        self.root.geometry("560x580")
        self.root.minsize(480, 520)
        self.root.configure(bg=BG_COLOUR)

        self.db = Database(DATABASE_PATH)
        self.quotes = load_quotes(QUOTES_PATH)

        # Images must be kept as attributes or Tkinter garbage-collects them
        self.app_icon = tk.PhotoImage(file=str(ICONS_DIR / "fitness.gif"))
        self.root.iconphoto(True, self.app_icon)
        self.toolbar_icons = {
            name: tk.PhotoImage(file=str(ICONS_DIR / f"{name}.gif")).subsample(12)
            for name in ("settings", "search", "tick")
        }

        self.failed_login_attempts = 0
        self.last_failed_login_time = 0.0

        self.user = None  # Row for the logged-in user
        self.new_account = {}  # Details collected across the sign-up pages
        self.page = None
        self.clock_job = None

        self.root.protocol("WM_DELETE_WINDOW", self.quit)
        self.start_page()

    # Layout helpers

    def new_page(self, title=None, title_font="heading"):
        """Clear the window and return a fresh, centred frame for the next page."""
        if self.clock_job is not None:
            self.root.after_cancel(self.clock_job)
            self.clock_job = None
        self.root.unbind("<Return>")
        if self.page is not None:
            self.page.destroy()

        self.page = tk.Frame(self.root, bg=BG_COLOUR)
        self.page.pack(expand=True, fill="both", padx=20, pady=20)
        if title:
            self.label(self.page, title, font=title_font, colour=HEADING_COLOUR).pack(pady=(0, 15))
        return self.page

    def label(self, parent, text, font="body", colour=TEXT_COLOUR, **options):
        return tk.Label(parent, text=text, font=FONTS[font], bg=BG_COLOUR, fg=colour, **options)

    def button(self, parent, text, command, font="body"):
        # highlightbackground stops macOS drawing a white box around the button
        return tk.Button(parent, text=text, command=command, font=FONTS[font],
                         highlightbackground=BG_COLOUR, padx=10, pady=4)

    def form(self, parent):
        """A two-column grid frame: labels on the left, inputs on the right."""
        frame = tk.Frame(parent, bg=BG_COLOUR)
        frame.pack(pady=5)
        frame.rows = 0
        return frame

    def form_field(self, form, text, hint=None, secret=False, value=""):
        self.label(form, text).grid(row=form.rows, column=0, sticky="e", padx=(0, 10), pady=6)
        entry = tk.Entry(form, font=FONTS["body"], width=20, show="*" if secret else "")
        entry.insert(0, str(value))
        entry.grid(row=form.rows, column=1, sticky="w", pady=6)

        if secret:  # OBJECTIVE 1.6
            toggle = self.button(form, "Show", None, font="small")
            toggle.config(command=lambda: self.toggle_visibility(entry, toggle))
            toggle.grid(row=form.rows, column=2, padx=(6, 0))

        if hint:
            form.rows += 1
            self.label(form, hint, font="small", colour=HEADING_COLOUR).grid(
                row=form.rows, column=1, columnspan=2, sticky="w")
        form.rows += 1
        return entry

    def toggle_visibility(self, entry, toggle):
        hidden = entry.cget("show") == "*"
        entry.config(show="" if hidden else "*")
        toggle.config(text="Hide" if hidden else "Show")

    def actions(self, parent, *buttons, primary=None):
        """A row of buttons. The primary action also runs when Enter is pressed."""
        frame = tk.Frame(parent, bg=BG_COLOUR)
        frame.pack(pady=15)
        for text, command in buttons:
            self.button(frame, text, command).pack(side="left", padx=6)
        if primary:
            self.root.bind("<Return>", lambda event: primary())
        return frame

    def back_button(self, command):
        self.button(self.page, "Back", command).pack(side="bottom", pady=(10, 0))

    def run_action(self, action, *args):
        """Run an action and show any validation error in a message box."""
        try:
            action(*args)
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    # Login / Sign up pages (OBJECTIVE 1.1)

    def start_page(self):
        page = self.new_page("Welcome!", title_font="title")
        self.label(page, "Your personal fitness tracker", font="subheading").pack(pady=(0, 30))
        self.button(page, "Login", self.login_page).pack(pady=8)
        self.button(page, "Create an account", self.create_account_page).pack(pady=8)
        self.button(page, "Forgot password?", self.forgot_password_page, font="small").pack(side="bottom", pady=20)

    def login_page(self):
        page = self.new_page("Login")
        form = self.form(page)
        username = self.form_field(form, "Username:")
        password = self.form_field(form, "Password:", secret=True)
        username.focus_set()

        submit = lambda: self.run_action(self.login, username.get().strip(), password.get())
        self.actions(page, ("Login", submit), primary=submit)
        self.back_button(self.start_page)

    def login(self, username, password):
        if not username or not password:
            raise ValueError("Please enter both username and password.")
        self.check_lockout()
        user = self.db.authenticate(username, password)
        if user is None:
            self.record_failed_login("Incorrect username or password!")
        else:
            self.complete_login(user)

    def forgot_password_page(self):  # OBJECTIVE 1.5
        page = self.new_page("Forgot password")
        self.label(page, "Log in with your 6-digit recovery passcode.", font="small",
                   colour=HEADING_COLOUR).pack(pady=(0, 10))
        form = self.form(page)
        username = self.form_field(form, "Username:")
        passcode = self.form_field(form, "Passcode:", secret=True)
        username.focus_set()

        submit = lambda: self.run_action(self.passcode_login, username.get().strip(), passcode.get().strip())
        self.actions(page, ("Login", submit), primary=submit)
        self.back_button(self.start_page)

    def passcode_login(self, username, passcode):
        if not username or not passcode:
            raise ValueError("Please enter both username and passcode.")
        self.check_lockout()
        user = self.db.authenticate_with_passcode(username, passcode)
        if user is None:
            self.record_failed_login("Incorrect username or passcode!")
        else:
            self.complete_login(user)

    def check_lockout(self):  # OBJECTIVE 1.3
        if time() - self.last_failed_login_time > LOCKOUT_SECONDS:
            self.failed_login_attempts = 0
        if self.failed_login_attempts >= MAX_LOGIN_ATTEMPTS:
            raise ValueError("Too many failed attempts. Login is locked for an hour.")

    def record_failed_login(self, message):
        self.failed_login_attempts += 1
        self.last_failed_login_time = time()
        remaining = MAX_LOGIN_ATTEMPTS - self.failed_login_attempts
        if remaining <= 0:
            raise ValueError("Too many failed attempts. Login is locked for an hour.")
        raise ValueError(f"{message} Attempts remaining: {remaining}")

    def complete_login(self, user):
        self.failed_login_attempts = 0
        self.user = user
        messagebox.showinfo("Login", "Login successful! Welcome to your fitness tracker.")
        self.home_page()

    # Account creation happens over three pages. Nothing is saved until the last one,
    # so going back or closing the app never leaves a half-created account.

    def create_account_page(self):
        page = self.new_page("Create an account")
        form = self.form(page)
        username = self.form_field(form, "Username:", hint="4 to 10 characters",
                                   value=self.new_account.get("username", ""))
        password = self.form_field(form, "Password:", hint="At least 8 characters", secret=True)
        age = self.form_field(form, "Age:", value=self.new_account.get("age", ""))
        username.focus_set()

        submit = lambda: self.run_action(self.save_account_details, username.get().strip(), password.get(), age.get().strip())
        self.actions(page, ("Next", submit), primary=submit)
        self.back_button(self.cancel_account_creation)

    def save_account_details(self, username, password, age):  # OBJECTIVE 1.2
        if not username or not password or not age:
            raise ValueError("Please enter all required information.")
        check_length(username, USERNAME_LENGTH, "Username")
        validate_password(password, username)
        parse_number(age, AGE_RANGE, "Age", unit=" years old")
        if self.db.username_taken(username):
            raise ValueError("This username already exists. Please choose a different username.")

        self.new_account.update(username=username, password=password, age=age)
        self.health_info_page()

    def health_info_page(self):
        page = self.new_page("Your health info")
        self.label(page, "Now let's gather your health info to personalise your fitness tracker.",
                   font="small", colour=HEADING_COLOUR, wraplength=420).pack(pady=(0, 10))
        form = self.form(page)
        bodyweight = self.form_field(form, "Bodyweight (kg):", value=self.new_account.get("bodyweight", ""))
        calorie_goal = self.form_field(form, "Daily calorie goal:", hint="Between 1500 and 10000",
                                       value=self.new_account.get("calorie_goal", ""))
        bodyweight.focus_set()

        submit = lambda: self.run_action(self.save_health_info, bodyweight.get().strip(), calorie_goal.get().strip())
        self.actions(page, ("Next", submit), primary=submit)
        self.back_button(self.create_account_page)

    def save_health_info(self, bodyweight, calorie_goal):  # OBJECTIVE 1.2
        if not bodyweight or not calorie_goal:
            raise ValueError("Please enter all required information.")
        parse_number(bodyweight, BODYWEIGHT_RANGE, "Bodyweight", float, " kg")
        parse_number(calorie_goal, CALORIE_GOAL_RANGE, "Calorie goal", unit=" calories")

        self.new_account.update(bodyweight=bodyweight, calorie_goal=calorie_goal)
        self.create_passcode_page()

    def create_passcode_page(self):
        page = self.new_page("Create a recovery passcode")
        self.label(page, "You can use this to log in if you forget your password.",
                   font="small", colour=HEADING_COLOUR).pack(pady=(0, 10))
        form = self.form(page)
        passcode = self.form_field(form, "6-digit passcode:", secret=True)
        passcode.focus_set()

        submit = lambda: self.run_action(self.create_account, passcode.get().strip())
        self.actions(page, ("Create account", submit), primary=submit)
        self.back_button(self.health_info_page)

    def create_account(self, passcode):  # OBJECTIVE 1.2, 1.5
        if not (len(passcode) == PASSCODE_LENGTH and passcode.isascii() and passcode.isdigit()):
            raise ValueError(f"Passcode must be exactly {PASSCODE_LENGTH} digits.")

        details = self.new_account
        try:
            user_id = self.db.create_user(
                username=details["username"],
                password=details["password"],
                passcode=passcode,
                age=int(details["age"]),
                bodyweight_kg=float(details["bodyweight"]),
                calorie_goal=int(details["calorie_goal"]),
            )
        except sqlite3.IntegrityError:
            raise ValueError("This username already exists. Please choose a different username.") from None

        self.new_account = {}
        self.user = self.db.get_user(user_id)
        messagebox.showinfo("Success", f"Account created successfully for {self.user['username']}!")
        self.welcome_page()

    def cancel_account_creation(self):
        self.new_account = {}
        self.start_page()

    # Welcome page / Home page

    def welcome_page(self):
        page = self.new_page("Welcome to your fitness tracker!")
        self.label(page, "Here you can log the exercises you do and the food and drinks "
                         "you have, to help you reach your goals and stay motivated.",
                   wraplength=420, justify="center").pack(pady=(10, 30))
        self.actions(page, ("Go to home screen", self.home_page), primary=self.home_page)

    def home_page(self):  # OBJECTIVE 2.6
        page = self.new_page()
        food_count, calories_eaten, exercise_count = self.db.todays_summary(self.user["id"])

        # Header: welcome message and clock on the left, icon buttons on the right
        header = tk.Frame(page, bg=BG_COLOUR)
        header.pack(fill="x")
        self.label(header, f"Welcome, {self.user['username']}", font="heading",
                   colour=HEADING_COLOUR).pack(side="left", anchor="n")

        toolbar = tk.Frame(header, bg=BG_COLOUR)
        toolbar.pack(side="right", anchor="n")
        for icon, command in (("tick", self.calorie_goal_page),
                              ("search", self.food_logger_page),  # OBJECTIVE 2.1
                              ("settings", self.settings_page)):
            tk.Button(toolbar, image=self.toolbar_icons[icon], command=command,
                      highlightbackground=BG_COLOUR).pack(side="left", padx=2)

        clock = self.label(page, "", font="small", justify="left")
        clock.pack(anchor="w", pady=(4, 15))
        self.update_clock(clock)

        # Today's stats
        stats = tk.Frame(page, bg=BG_COLOUR)
        stats.pack(pady=5)
        for row, (name, value) in enumerate((
            ("Calorie goal:", self.user["calorie_goal"]),
            ("Calories eaten today:", calories_eaten),
            ("Food/drink logged today:", food_count),
            ("Exercises logged today:", exercise_count),
        )):
            self.label(stats, name, colour=HEADING_COLOUR).grid(row=row, column=0, sticky="e", padx=(0, 10), pady=3)
            self.label(stats, value, colour=HEADING_COLOUR).grid(row=row, column=1, sticky="w", pady=3)

        self.actions(page, ("Log food/drink", self.food_logger_page),
                     ("Log exercise", self.exercise_logger_page),
                     ("My progress", self.progress_page))

        quote = random.choice(self.quotes) if self.quotes else DEFAULT_QUOTE
        self.label(page, quote, font="body", colour="black", wraplength=440, justify="center").pack(pady=(10, 0))

    def update_clock(self, clock):  # OBJECTIVE 2.3
        clock.config(text=strftime("%I:%M:%S %p\n%A\n%B %d, %Y"))
        self.clock_job = self.root.after(1000, self.update_clock, clock)

    # Food logger / Exercise logger / Progress / Calorie goal pages

    def food_logger_page(self):
        page = self.new_page("Log food or drink")
        form = self.form(page)
        name = self.form_field(form, "Food or drink:", hint="3 to 20 characters")
        calories = self.form_field(form, "Calories:")
        name.focus_set()

        submit = lambda: self.run_action(self.log_food, name, calories)
        self.actions(page, ("Log food/drink", submit), primary=submit)
        self.back_button(self.home_page)

    def log_food(self, name_entry, calories_entry):  # OBJECTIVE 1.5
        name, calories = name_entry.get().strip(), calories_entry.get().strip()
        if not name or not calories:
            raise ValueError("Please enter a food or drink and its calories before logging.")
        check_length(name, ITEM_NAME_LENGTH, "Food or drink name")
        calories = parse_number(calories, FOOD_CALORIES_RANGE, "Calories")

        self.db.log_food(self.user["id"], name, calories)
        messagebox.showinfo("Food/Drink Logged", f"{name} ({calories} calories) logged successfully!")
        name_entry.delete(0, "end")
        calories_entry.delete(0, "end")
        name_entry.focus_set()

    def exercise_logger_page(self):
        page = self.new_page("Log exercise")
        form = self.form(page)
        name = self.form_field(form, "Exercise:", hint="3 to 20 characters")
        name.focus_set()

        submit = lambda: self.run_action(self.log_exercise, name)
        self.actions(page, ("Log", submit), primary=submit)
        self.back_button(self.home_page)

    def log_exercise(self, name_entry):
        name = name_entry.get().strip()
        if not name:
            raise ValueError("Please enter an exercise before logging.")
        check_length(name, ITEM_NAME_LENGTH, "Exercise name")

        self.db.log_exercise(self.user["id"], name)
        messagebox.showinfo("Exercise Logged", f"{name} logged successfully!")
        name_entry.delete(0, "end")
        name_entry.focus_set()

    def progress_page(self):
        page = self.new_page(f"Keep it up, {self.user['username']}!")
        form = self.form(page)
        bodyweight = self.form_field(form, "Bodyweight (kg):", value=self.user["bodyweight_kg"])
        calorie_goal = self.form_field(form, "Daily calorie goal:", value=self.user["calorie_goal"])

        submit = lambda: self.run_action(self.save_progress, bodyweight.get().strip(), calorie_goal.get().strip())
        self.actions(page, ("Save", submit), primary=submit)
        self.back_button(self.home_page)

    def save_progress(self, bodyweight, calorie_goal):
        bodyweight = parse_number(bodyweight, BODYWEIGHT_RANGE, "Bodyweight", float, " kg")
        calorie_goal = parse_number(calorie_goal, CALORIE_GOAL_RANGE, "Calorie goal", unit=" calories")

        self.db.update_user(self.user["id"], bodyweight_kg=bodyweight, calorie_goal=calorie_goal)
        self.user = self.db.get_user(self.user["id"])
        messagebox.showinfo("Success", f"Saved! Bodyweight: {bodyweight} kg, calorie goal: {calorie_goal}.")

    def calorie_goal_page(self):
        page = self.new_page("Today's calorie goal")
        _, calories_eaten, _ = self.db.todays_summary(self.user["id"])
        goal = self.user["calorie_goal"]

        if calories_eaten >= goal:
            message = f"Congrats {self.user['username']}!\nYou reached your calorie goal of {goal} calories today."
        else:
            message = (f"You have had {calories_eaten} of your {goal} calories today.\n"
                       f"{goal - calories_eaten} calories to go!")
        self.label(page, message, font="subheading", colour=HEADING_COLOUR,
                   wraplength=440, justify="center").pack(pady=30)
        self.back_button(self.home_page)

    # Settings / My profile / Log out

    def settings_page(self):
        page = self.new_page("Settings")
        self.button(page, "My profile", self.profile_page).pack(pady=8)
        self.button(page, "Log out", self.log_out).pack(pady=8)
        self.back_button(self.home_page)

    def profile_page(self):
        page = self.new_page("My Profile", title_font="title")
        details = tk.Frame(page, bg=BG_COLOUR)
        details.pack(pady=5)
        for row, (name, value) in enumerate((
            ("Username:", self.user["username"]),
            ("Age:", self.user["age"]),
            ("Bodyweight (kg):", self.user["bodyweight_kg"]),
            ("Calorie goal:", self.user["calorie_goal"]),
        )):
            self.label(details, name).grid(row=row, column=0, sticky="e", padx=(0, 10), pady=4)
            self.label(details, value, colour=HEADING_COLOUR).grid(row=row, column=1, sticky="w", pady=4)

        self.actions(page, ("Change details", self.change_details_page))
        self.back_button(self.settings_page)

    def change_details_page(self):
        page = self.new_page("Change details")
        form = self.form(page)
        username = self.form_field(form, "Username:", hint="4 to 10 characters", value=self.user["username"])
        age = self.form_field(form, "Age:", value=self.user["age"])

        submit = lambda: self.run_action(self.save_details, username.get().strip(), age.get().strip())
        self.actions(page, ("Save", submit), primary=submit)
        self.back_button(self.profile_page)

    def save_details(self, username, age):
        check_length(username, USERNAME_LENGTH, "Username")
        age = parse_number(age, AGE_RANGE, "Age", unit=" years old")
        if self.db.username_taken(username, exclude_user_id=self.user["id"]):
            raise ValueError("This username already exists. Please choose a different username.")

        self.db.update_user(self.user["id"], username=username, age=age)
        self.user = self.db.get_user(self.user["id"])
        messagebox.showinfo("Success", "Your details have been updated!")
        self.profile_page()

    def log_out(self):
        if messagebox.askyesno("Log out", "Are you sure you want to log out?"):
            self.user = None
            self.start_page()

    def quit(self):
        self.db.close()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    FitnessTracker(root)
    root.mainloop()
