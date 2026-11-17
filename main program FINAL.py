# Fitness Tracker NEA 2024
# This is the complete Python code for the fitness tracker which will be documented in the technical solution

import random  # Needed for retrieving a random quote
import sqlite3  # Needed for creating the database for login system
import bcrypt  # Needed for hashing user passwords in database
from time import *  # Needed for the clock in the main home screen
from tkinter import *  # Needed for the GUI
from tkinter import messagebox  # Needed for the error messages


class fitness_tracker:
    def __init__(self, master):

        # Creates the window
        self.master = master
        self.master.title("Fitness Tracker")
        self.master.geometry("500x450")
        self.master.config(bg="#52a6de")
        fitness_icon = PhotoImage(file="fitness_icon.png")
        self.master.iconphoto(False, fitness_icon)

        # Constants
        self.last_login_attempt_time = 0
        self.login_attempts_count = 0

        self.exercise_count = 0
        self.food_count = 0

        # Fonts and font colours
        self.bg_colour1 = "#52a6de"
        self.font1 = ("Helvetica", 25, "bold")
        self.font2 = ("Arial", 17, "bold")
        self.font3 = ("Arial", 13, "bold")
        self.font4 = ("Arial", 10, "bold")
        self.font5 = ("Arial", 11, "bold")
        self.font6 = ("Arial", 9, "bold")
        self.font7 = ("Helvetica", 20, "bold")

        # Connects to SQLite3
        self.conn = sqlite3.connect("log_in_system1.db")
        self.cursor = self.conn.cursor()

        self.font_colour1 = "Navy"
        self.font_colour2 = "White"

        # Creates the table for login system
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                age INTEGER NOT NULL,
                bodyweight FLOAT NOT NULL,
                calories INTEGER NOT NULL,
                passcode TEXT DEFAULT NULL)''')
        self.conn.commit()

        # Stores sensitive info as instance attributes
        self.current_user_id = None
        self.current_username = None
        self.current_age = None
        self.current_bodyweight = None

        self.main_login_page()

    # Login / Sign Up pages of fitness tracker (OBJECTIVE 1.1)

    def main_login_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        login_label = Label(self.master, text="Welcome!", font=self.font1, bg=self.bg_colour1, fg=self.font_colour1)
        login_label.pack(pady=20)

        login_button = Button(self.master, text="Login", font=self.font3, command=self.login_page)
        login_button.pack(pady=20)

        create_account_button = Button(self.master, text="Create an account", font=self.font3, command=self.create_account_page)
        create_account_button.pack(pady=20)

        forgot_password_button = Button(self.master, text="Forgot password?", font=self.font5, bg=self.font_colour2, fg=self.font_colour1, command=self.forgot_password_page)
        forgot_password_button.pack(side=BOTTOM, pady=40)

    def login_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        login_label = Label(self.master, text="Login", font=self.font7, bg=self.bg_colour1, fg=self.font_colour1)
        login_label.pack(pady=5)

        username_label = Label(self.master, text="Username:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        username_label.pack()

        username_entry = Entry(self.master, font=self.font3)
        username_entry.pack(pady=10)

        password_label = Label(self.master, text="Password:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        password_label.pack()

        password_entry = Entry(self.master, font=self.font3, show="*")
        password_entry.pack(pady=5)

        # Store password_entry as an instance attribute
        self.password_entry = password_entry

        show_password_button = Button(self.master, font=self.font6, text="show password", command=self.show_password)
        show_password_button.pack(pady=10, ipadx=1, ipady=1)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.main_login_page)
        back_button.pack(side=BOTTOM, pady=10)

        login_button = Button(self.master, text="Login", font=self.font3, command=lambda: self.login_action(username_entry.get(), password_entry.get()))
        login_button.pack(side=BOTTOM, pady=10)

    def login_action(self, username, password):
        try:
            if username and password:
                if time() - self.last_login_attempt_time > 3600:
                    self.login_attempts_count = 0

                if self.login_attempts_count >= 5:
                    raise ValueError("Too many failed attempts. Account locked for an hour.")

                self.cursor.execute("SELECT * FROM users WHERE username=?", (username,))
                user = self.cursor.fetchone()

                if user:
                    hashed_password = user[2]
                    if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                        self.login_attempts_count = 0
                        messagebox.showinfo("Login", "Login successful! Welcome to your fitness tracker.")
                        self.current_user_id = user[0]
                        self.current_username = user[1]
                        self.current_age = user[3]
                        self.current_bodyweight = user[4]
                        self.home_page()
                    else:
                        # Call the login_attempts function for wrong password
                        self.login_attempts(username, password)
                else:
                    # Call the login_attempts function for user not found
                    self.login_attempts(username, password)
            else:
                raise ValueError("Please enter both username and password.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def login_attempts(self, username, password):  # OBJECTIVE 1.3
        try:
            # Check if enough time has passed since the last login attempt
            if time() - self.last_login_attempt_time > 3600:  # 3600 seconds = 1 hour
                self.login_attempts_count = 0  # Reset attempts after 1 hour

            if self.login_attempts_count >= 5:
                # Display a message and lock the user
                raise ValueError("Too many failed attempts. Account locked for an hour.")

            # Increment login attempts and update the timestamp
            self.login_attempts_count += 1
            self.last_login_attempt_time = time()

            # Show an error message with the remaining attempts
            if self.login_attempts_count >= 5:
                raise ValueError("Too many failed attempts. Account locked for an hour.")
            else:
                raise ValueError(f"Incorrect username or password! Attempts remaining: {5 - self.login_attempts_count}")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def create_account_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        create_account_label = Label(self.master, text="Create an account", font=self.font7, bg=self.bg_colour1, fg=self.font_colour1)
        create_account_label.pack(pady=10)

        username_label = Label(self.master, text="Username:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        username_label.pack()

        username_entry = Entry(self.master, font=self.font3)
        username_entry.pack(pady=10)

        password_label = Label(self.master, text="Password:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        password_label.pack(pady=(0, 5))

        password_minimum_length_label = Label(self.master, text="Password must be at least 8 characters long.", font=self.font4, bg=self.bg_colour1, fg=self.font_colour1)
        password_minimum_length_label.pack()

        password_entry = Entry(self.master, font=self.font3, show="*")
        password_entry.pack(pady=5)

        # Store password_entry as an instance attribute
        self.password_entry = password_entry

        show_password_button = Button(self.master, font=self.font6, text="show password", command=self.show_password)
        show_password_button.pack(pady=10, ipadx=1, ipady=1)

        age_label = Label(self.master, text="Age:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        age_label.pack(pady=5)

        age_entry = Entry(self.master, font=self.font3)
        age_entry.pack(pady=5)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.main_login_page)
        back_button.pack(side=BOTTOM, pady=10)

        create_button = Button(self.master, text="Create", font=self.font3, command=lambda: self.create_account_action(username_entry.get(), password_entry.get(), age_entry.get()))
        create_button.pack(side=BOTTOM, pady=10)

    def show_password(self):  # OBJECTIVE 1.6
        if self.password_entry.cget("show") == "*":
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def create_account_action(self, username, password, age):
        try:
            if username and password and age:  # OBJECTIVE 1.2
                if len(password) < 8:
                    raise ValueError("Password must be at least 8 characters long.")
                if len(password) > 128:
                    raise ValueError("Password is too long.")
                if len(password.encode('utf-8')) > 72:
                    raise ValueError("Password must not exceed 72 bytes.")
                try:
                    age = int(age)
                except ValueError:
                    raise ValueError("You must enter a valid number for your age.")
                if age > 150:
                    raise ValueError("You must be between 16 and 150 years old to create an account.")
                if age < 16:
                    raise ValueError("You must be at least 16 years old to create an account.")  # Checks if user is under 16 (OBJECTIVE 1.2)
                if len(username) < 4:
                    raise ValueError("Your username must be at least 4 characters long.")
                if len(username) > 10:
                    raise ValueError("Your username is too long.")
                if username == password:
                    raise ValueError("Password cannot be the same as the username. Please choose a different password.")

                self.cursor.execute("SELECT user_ID FROM users WHERE username=?", (username,))
                if self.cursor.fetchone():
                    raise ValueError("This username already exists. Please choose a different username.")

                hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
                self.cursor.execute("INSERT INTO users (username, password, age, bodyweight, calories, passcode) VALUES (?, ?, ?, ?, ?, ?)", (username, hashed_password, age, 0.0, 0, None))
                self.conn.commit()

                messagebox.showinfo("Success", f"Account created successfully for user: {username}")
                self.current_user_id = self.cursor.lastrowid  # Get the last inserted user_ID
                self.current_username = username
                self.current_age = age
                self.get_health_info_page()
            else:
                raise ValueError("Please enter all required information.")
        except (ValueError, sqlite3.IntegrityError) as e:
            messagebox.showerror("Error", str(e))

    def forgot_password_page(self):  # OBJECTIVE 1.5
        for widget in self.master.winfo_children():
            widget.destroy()

        login_label = Label(self.master, text="Login", font=self.font7, bg=self.bg_colour1, fg=self.font_colour1)
        login_label.pack(pady=5)

        username_label = Label(self.master, text="Username:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        username_label.pack()

        username_entry = Entry(self.master, font=self.font3)
        username_entry.pack(pady=(0, 10))

        passcode_label = Label(self.master, text="Passcode:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        passcode_label.pack(pady=(10, 5))

        passcode_entry = Entry(self.master, font=self.font3, show="*")
        passcode_entry.pack()

        # Store passcode_entry as an instance attribute
        self.passcode_entry = passcode_entry

        show_passcode_button = Button(self.master, font=self.font6, text="show passcode", command=self.show_passcode)
        show_passcode_button.pack(pady=10, ipadx=1, ipady=1)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.main_login_page)
        back_button.pack(side=BOTTOM, pady=10)

        login_button = Button(self.master, text="Login", font=self.font3, command=lambda: self.forgot_password_action(username_entry.get(), passcode_entry.get()))
        login_button.pack(side=BOTTOM, pady=10)

    def forgot_password_action(self, username, passcode):  # OBJECTIVE 1.5
        try:
            if username and passcode:
                if time() - self.last_login_attempt_time > 3600:
                    self.login_attempts_count = 0

                if self.login_attempts_count >= 5:
                    raise ValueError("Too many failed attempts. Account locked for an hour.")

                self.cursor.execute("SELECT * FROM users WHERE username=?", (username,))
                user = self.cursor.fetchone()

                if user and user[6] is not None:
                    hashed_passcode_db = user[6]  # Retrieve hashed passcode from the database
                    if bcrypt.checkpw(passcode.encode('utf-8'), hashed_passcode_db):
                        self.login_attempts_count = 0
                        messagebox.showinfo("Login", "Login successful! Welcome to your fitness tracker.")
                        self.current_user_id = user[0]
                        self.current_username = user[1]
                        self.current_age = user[3]
                        self.current_bodyweight = user[4]
                        self.home_page()
                    else:
                        self.login_attempts(username, passcode)
                else:
                    self.login_attempts(username, passcode)
            else:
                raise ValueError("Please enter both username and passcode.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_passcode(self):
        if self.passcode_entry.cget("show") == "*":
            self.passcode_entry.config(show="")
        else:
            self.passcode_entry.config(show="*")

    def get_health_info_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        health_info_label = Label(self.master, text="You have successfully created an account!\nNow it is time to gather your health info to give you your personalised fitness tracker.", font=self.font6, bg=self.bg_colour1, fg=self.font_colour1)
        health_info_label.pack(pady=20)

        bodyweight_label = Label(self.master, text="Enter your bodyweight:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        bodyweight_label.pack()

        bodyweight_entry = Entry(self.master, font=self.font3)
        bodyweight_entry.pack(pady=10)

        calorie_goal_label = Label(self.master, text="Enter your calorie goal:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        calorie_goal_label.pack()

        calorie_goal_entry = Entry(self.master, font=self.font3)
        calorie_goal_entry.pack(pady=10)

        save_button = Button(self.master, text="Save", font=self.font3, command=lambda: self.get_health_info_action(bodyweight_entry.get(), calorie_goal_entry.get(), self.current_username))
        save_button.pack(pady=20)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.create_account_page)
        back_button.pack(pady=20)

    def get_health_info_action(self, bodyweight, calories, username):  # OBJECTIVE 1.2
        try:
            if bodyweight and calories:
                # Check if user input is a valid number. Bodyweight can only be a positive integer or float number
                if not (bodyweight.replace('.', '', 1).isdigit() or bodyweight.isdigit()):
                    raise ValueError("Please enter a valid number for your bodyweight.")
                if not calories.isdigit():
                    raise ValueError("Please enter a valid number for your calorie goal.")

                # Convert the bodyweight to float and calorie goal to integer
                bodyweight_numeric = float(bodyweight)
                calories_numeric = int(calories)

                # Check if user weighs less than 30 KG and display appropriate error message
                if bodyweight_numeric < 30:
                    raise ValueError("You must weigh at least 30 KG to create an account.")
                if calories_numeric < 1500:
                    raise ValueError("Your calorie goal is too small. Please choose between 1500 and 10000 calories.")

                # Check if user weighs more than 150 KG and display appropriate error message
                if bodyweight_numeric > 150:
                    raise ValueError("You must weigh no more than 150 KG to create an account.")
                if calories_numeric > 10000:
                    raise ValueError("Your calorie goal is too high. Please choose between 1500 and 10000 calories.")

                # Update the database with the numeric bodyweight and calorie goal
                self.cursor.execute("UPDATE users SET bodyweight=?, calories=? WHERE user_ID=?", (bodyweight_numeric, calories_numeric, self.current_user_id))
                self.conn.commit()

                self.current_bodyweight = bodyweight_numeric

                messagebox.showinfo("Success", f"Bodyweight saved: {bodyweight_numeric}\nCalorie goal saved: {calories_numeric}")
                self.create_passcode_page()
            else:
                raise ValueError("Please enter all required information.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def create_passcode_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        passcode_label = Label(self.master, text="Create a 6-digit Passcode", font=self.font7, bg=self.bg_colour1, fg=self.font_colour1)
        passcode_label.pack(pady=10)

        passcode_entry = Entry(self.master, font=self.font3, show="*")
        passcode_entry.pack(pady=10)

        create_passcode_button = Button(self.master, text="Create Passcode", font=self.font3, command=lambda: self.create_passcode_action(passcode_entry.get()))
        create_passcode_button.pack(pady=20)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.main_login_page)
        back_button.pack(pady=20)

    def create_passcode_action(self, passcode):  # OBJECTIVE 1.2
        try:
            if passcode:
                if len(passcode) == 6 and passcode.isascii() and passcode.isdigit():  # OBJECTIVE 1.5
                    # Hash the passcode
                    hashed_passcode = bcrypt.hashpw(passcode.encode('utf-8'), bcrypt.gensalt())

                    # Update the database with the hashed passcode
                    self.cursor.execute("UPDATE users SET passcode=? WHERE user_ID=?", (hashed_passcode, self.current_user_id))
                    self.conn.commit()

                    messagebox.showinfo("Success", "Passcode created successfully!")
                    self.welcome_page()
                else:
                    raise ValueError("Passcode must be exactly 6 digits.")
            else:
                raise ValueError("Please enter a passcode.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    # Welcome Page / Home Page of fitness tracker:

    def welcome_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        welcome_label = Label(self.master, text="Welcome to your fitness tracker!", font=self.font7, bg=self.bg_colour1, fg=self.font_colour1)
        welcome_label.pack(pady=(50, 5))

        description_label = Label(self.master, text="In here you will be able to log exercises,\nfood and drinks you eat to reach your goals\nand always be motivated to work out.\nPress OK to proceed to the home screen.", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        description_label.pack(pady=(5, 50))

        ok_button = Button(self.master, text="OK", font=self.font3, command=self.home_page)
        ok_button.pack()

    def home_page(self):  # OBJECTIVE 2.6
        for widget in self.master.winfo_children():
            widget.destroy()

        self.cursor.execute("SELECT calories FROM users WHERE user_ID=?", (self.current_user_id,))
        user_details = self.cursor.fetchone()
        calories = user_details[0] if user_details else 0

        self.settings_photo = PhotoImage(file="settings_icon.png")
        self.settings_icon = self.settings_photo.subsample(12, 12)

        self.search_photo = PhotoImage(file="search_icon.png")  # OBJECTIVE 2.1
        self.search_icon = self.search_photo.subsample(12, 12)

        self.tick_photo = PhotoImage(file="tick_icon.png")
        self.tick_icon = self.tick_photo.subsample(12, 12)

        welcome_label = Label(self.master, text=f"Welcome, {self.current_username}", font=self.font7, bg=self.bg_colour1, fg=self.font_colour1)
        welcome_label.grid(row=0, column=1, columnspan=1, pady=(5, 5), padx=(0, 100), sticky="N")

        time_label = Label(self.master, font=self.font4, bg=self.bg_colour1, fg=self.font_colour2)
        time_label.grid(row=1, column=0, pady=1, padx=(5, 0), sticky="NW")

        day_label = Label(self.master, font=self.font4, bg=self.bg_colour1, fg=self.font_colour2)
        day_label.grid(row=2, column=0, pady=1, padx=(5, 0), sticky="NW")

        date_label = Label(self.master, font=self.font4, bg=self.bg_colour1, fg=self.font_colour2)
        date_label.grid(row=3, column=0, pady=1, padx=(5, 0), sticky="NW")

        settings_button = Button(self.master, image=self.settings_icon, command=self.settings_page)
        settings_button.grid(row=0, column=2, pady=5, padx=(0, 5), sticky="NE")

        search_button = Button(self.master, image=self.search_icon, command=self.search_page)
        search_button.grid(row=1, column=2, pady=5, padx=(0, 5), sticky="NE")

        tick_button = Button(self.master, image=self.tick_icon, command=self.completed_page)
        tick_button.grid(row=2, column=2, pady=5, padx=(0, 5), sticky="NE")

        food_drink_logged_label = Label(self.master, text=f"Food/Drink Logged: {self.food_count}", font=self.font3, bg=self.bg_colour1, fg=self.font_colour1)
        food_drink_logged_label.grid(row=4, column=1, pady=10, sticky="S")

        calorie_goal_label = Label(self.master, text=f"Calorie Goal: {calories}", font=self.font3, bg=self.bg_colour1, fg=self.font_colour1)
        calorie_goal_label.grid(row=5, column=1, pady=10, sticky="S")

        my_progress_button = Button(self.master, text="My progress", font=self.font3, command=self.my_progress_page)
        my_progress_button.grid(row=7, column=1, pady=10, sticky="S")

        exercises_logged_label = Label(self.master, text=f"Exercises Logged: {self.exercise_count}", font=self.font3, bg=self.bg_colour1, fg=self.font_colour1)
        exercises_logged_label.grid(row=8, column=1, pady=10, sticky="S")

        log_exercise_button = Button(self.master, text="Log exercise", font=self.font3, command=self.exercise_logger_page)
        log_exercise_button.grid(row=9, column=1, pady=(0, 10), sticky="S")

        self.motivational_quote = self.get_random_quote("motivational_quotes.txt")

        motivational_quote_label = Label(self.master, text=self.motivational_quote, font=self.font3, bg=self.bg_colour1, wraplength=300)
        motivational_quote_label.grid(row=10, column=1, pady=(10, 5), sticky="S")

        # Call the update_date_time method to continuously update time, day, and date
        self.update_date_time(time_label, day_label, date_label)

    # Search Bar / Exercise Logger / View Progress Page / Motivational Quote Label:

    def search_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        main_label = Label(self.master, text="What food or drink would you like to log?", font=self.font3, bg=self.bg_colour1, fg=self.font_colour1)
        main_label.pack(pady=(50, 10))

        food_or_drink_label = Label(self.master, text="Food or drink name:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        food_or_drink_label.pack(pady=5)

        food_drink_length = Label(self.master, text="Must be between 3 and 20 characters long", font=self.font4, bg=self.bg_colour1, fg=self.font_colour1)
        food_drink_length.pack(pady=(5, 0))

        food_or_drink_entry = Entry(self.master, font=self.font3)
        food_or_drink_entry.pack(pady=(0, 10))

        calories_label = Label(self.master, text="Number of calories:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour2)
        calories_label.pack(pady=5)

        calories_entry = Entry(self.master, font=self.font3)
        calories_entry.pack()

        log_food_drink_button = Button(self.master, text="Log food/drink", font=self.font3, command=lambda: self.log_food_drink(food_or_drink_entry.get(), calories_entry.get()))
        log_food_drink_button.pack(pady=10)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.home_page)
        back_button.pack(side=BOTTOM, pady=10)

    def log_food_drink(self, food_or_drink, calories):
        try:
            if food_or_drink and calories:  # OBJECTIVE 1.5
                if len(food_or_drink) > 20:
                    raise ValueError("Food or drink name is too long. Please enter a shorter name.")
                if len(food_or_drink) < 3:
                    raise ValueError("Food or drink name is too short. Please enter a longer name.")
                if not calories.isdigit():
                    raise ValueError("Please enter a valid number of calories.")

                calories_numeric = int(calories)
                if calories_numeric <= 0:
                    raise ValueError("The number of calories must be greater than zero.")

                self.food_count += 1
                messagebox.showinfo("Food/Drink Logged", f"{food_or_drink} logged successfully!")
            else:
                raise ValueError("Please enter a food or drink and its calories before logging.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        return self.food_count

    def my_progress_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        self.cursor.execute("SELECT username, bodyweight, calories FROM users WHERE user_ID=?", (self.current_user_id,))
        user_details = self.cursor.fetchone()
        if user_details:
            main_progress_label = Label(self.master, text=f"Good progress! {user_details[0]}", bg=self.bg_colour1, font=self.font2, fg=self.font_colour1)
            main_progress_label.grid(row=1, column=0, pady=(10, 5), padx=5)

            weight_label = Label(self.master, text="Current Body Weight in KG:", bg=self.bg_colour1, font=self.font3)
            weight_label.grid(row=2, column=0, pady=5, padx=5)

            weight_value = Label(self.master, text=user_details[1], bg=self.bg_colour1, font=self.font3)
            weight_value.grid(row=2, column=1, pady=5, padx=5)

            calories_label = Label(self.master, text="Calorie Goal:", bg=self.bg_colour1, font=self.font3)
            calories_label.grid(row=3, column=0, pady=5, padx=5)

            calories_value = Label(self.master, text=user_details[2], bg=self.bg_colour1, font=self.font3)
            calories_value.grid(row=3, column=1, pady=5, padx=5)

        change_weight_label = Label(self.master, text="Change Body Weight:", bg=self.bg_colour1, font=self.font3, fg=self.font_colour2)
        change_weight_label.grid(row=4, column=0, pady=10, padx=5)

        change_weight_entry = Entry(self.master, font=self.font3)
        change_weight_entry.grid(row=4, column=1, pady=10)

        enter_new_weight_button = Button(self.master, text="Enter new weight", font=self.font3, command=lambda: self.my_progress_action(change_weight_entry.get()))
        enter_new_weight_button.grid(row=5, column=1, pady=10, padx=5)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.home_page)
        back_button.grid(row=6, column=0, sticky="S")

    def my_progress_action(self, new_bodyweight):
        try:
            if new_bodyweight:
                # Check if new_bodyweight is a valid number
                if not (new_bodyweight.replace('.', '', 1).isdigit() or new_bodyweight.isdigit()):
                    raise ValueError("Please enter a valid number for your new weight.")

                new_bodyweight_numeric = float(new_bodyweight)
                if new_bodyweight_numeric < 30:
                    raise ValueError("You must weigh at least 30 KG.")
                if new_bodyweight_numeric > 150:
                    raise ValueError("You must weigh no more than 150 KG.")

                # Update the current user's weight in the database
                self.cursor.execute("UPDATE users SET bodyweight=? WHERE user_ID=?", (new_bodyweight_numeric, self.current_user_id))
                self.conn.commit()

                # Update the current_bodyweight attribute
                self.current_bodyweight = new_bodyweight_numeric

                messagebox.showinfo("Success", f"Your weight has been updated to {self.current_bodyweight} KG. Congratulations on your progress!")
                self.my_progress_page()
            else:
                raise ValueError("Please enter a valid bodyweight.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def exercise_logger_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        exercise_label = Label(self.master, text="Enter the exercise you did:", font=self.font3, bg=self.bg_colour1, fg=self.font_colour1)
        exercise_label.pack(pady=(50, 5))

        exercise_entry = Entry(self.master, font=self.font3)
        exercise_entry.pack()

        log_button = Button(self.master, text="Log", font=self.font3, command=lambda: self.log_exercise(exercise_entry.get()))
        log_button.pack(pady=20)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.home_page)
        back_button.pack(side=BOTTOM, pady=10)

    def log_exercise(self, exercise):
        try:
            if exercise:
                if len(exercise) > 20:
                    raise ValueError("Exercise name is too long. Please enter a shorter name.")
                if len(exercise) < 3:
                    raise ValueError("Exercise name is too short. Please enter a longer name.")

                self.exercise_count += 1
                messagebox.showinfo("Exercise Logged", f"{exercise} logged successfully!")
            else:
                raise ValueError("Please enter a valid exercise before logging.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        return self.exercise_count

    def completed_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        self.cursor.execute("SELECT username, calories FROM users WHERE user_ID=?", (self.current_user_id,))
        user_details = self.cursor.fetchone()
        if user_details:
            congrats_message = Label(self.master, text=f"Congrats {user_details[0]}!\nYou reached your calorie goal of {user_details[1]} calories", font=self.font2, bg=self.bg_colour1, fg=self.font_colour1, wraplength=450)
            congrats_message.pack(pady=50, padx=5)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.home_page)
        back_button.pack(side=BOTTOM, pady=10)

    def get_random_quote(self, file_path):  # OBJECTIVE 2.4
        with open(file_path, 'r', encoding='utf-8') as file:
            quotes = [quote.strip() for quote in file.readlines() if quote.strip()]
        return random.choice(quotes) if quotes else ""

    # Settings / My Profile / Log Out Page of fitness tracker:

    def settings_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        my_profile_button = Button(self.master, text="My profile", font=self.font3, command=self.my_profile_page)
        my_profile_button.pack(pady=(50, 10))

        log_out_button = Button(self.master, text="Log out", font=self.font3, command=self.log_out_page)
        log_out_button.pack(pady=10)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.home_page)
        back_button.pack(side=BOTTOM, pady=10)

    def my_profile_page(self):
        # Clear existing widgets
        for widget in self.master.winfo_children():
            widget.destroy()

        my_profile_title = Label(self.master, text="My Profile", font=self.font1, bg=self.bg_colour1, fg=self.font_colour1)
        my_profile_title.grid(row=0, column=0, pady=5, padx=5)

        # Fetch user details from the database
        self.cursor.execute("SELECT username, age, bodyweight, calories FROM users WHERE user_ID=?", (self.current_user_id,))
        user_details = self.cursor.fetchone()

        # Display user details
        if user_details:
            username_label = Label(self.master, text="Username:", bg=self.bg_colour1, font=self.font3)
            username_label.grid(row=1, column=0, pady=(10, 5), padx=5)

            username_value = Label(self.master, text=user_details[0], bg=self.bg_colour1, font=self.font3)
            username_value.grid(row=1, column=1, pady=5, padx=5)

            age_title_label = Label(self.master, text="Current Age:", bg=self.bg_colour1, font=self.font3)
            age_title_label.grid(row=2, column=0, pady=5, padx=5)

            age_label = Label(self.master, text=user_details[1], bg=self.bg_colour1, font=self.font3)
            age_label.grid(row=2, column=1, pady=5, padx=5)

            weight_label = Label(self.master, text="Current Body Weight in KG:", bg=self.bg_colour1, font=self.font3)
            weight_label.grid(row=3, column=0, pady=5, padx=5)

            weight_value = Label(self.master, text=user_details[2], bg=self.bg_colour1, font=self.font3)
            weight_value.grid(row=3, column=1, pady=5, padx=5)

            calories_label = Label(self.master, text="Calorie Goal:", bg=self.bg_colour1, font=self.font3)
            calories_label.grid(row=4, column=0, pady=5, padx=5)

            calories_value = Label(self.master, text=user_details[3], bg=self.bg_colour1, font=self.font3)
            calories_value.grid(row=4, column=1, pady=5, padx=5)

        change_details_button = Button(self.master, text="Change details?", font=self.font3, command=self.change_age_page)
        change_details_button.grid(row=5, column=0, pady=50)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.home_page)
        back_button.grid(row=6, column=0, pady=50)

    def change_age_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        self.cursor.execute("SELECT age FROM users WHERE user_ID=?", (self.current_user_id,))
        user_details = self.cursor.fetchone()

        change_username_label = Label(self.master, text="Change username:", bg=self.bg_colour1, font=self.font3, fg=self.font_colour2)
        change_username_label.grid(row=1, column=0, pady=10, padx=5)

        change_username_entry = Entry(self.master, font=self.font3)
        change_username_entry.grid(row=1, column=1, pady=10)

        enter_username_button = Button(self.master, text="Enter new username", font=self.font3, command=lambda: self.change_username_action(change_username_entry.get()))
        enter_username_button.grid(row=1, column=2, pady=10, padx=10)

        change_age_label = Label(self.master, text="Change age:", bg=self.bg_colour1, font=self.font3, fg=self.font_colour2)
        change_age_label.grid(row=2, column=0, pady=10, padx=5)

        change_age_entry = Entry(self.master, font=self.font3)
        change_age_entry.grid(row=2, column=1, pady=10)

        enter_age_button = Button(self.master, text="Enter new age", font=self.font3, command=lambda: self.change_age_action(change_age_entry.get()))
        enter_age_button.grid(row=2, column=2, pady=10, padx=10)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.my_profile_page)
        back_button.grid(row=3, column=0, pady=50)

    def change_username_action(self, new_username):
        try:
            if new_username:
                if len(new_username) < 4:
                    raise ValueError("Your username must be at least 4 characters long.")
                if len(new_username) > 10:
                    raise ValueError("Your username is too long.")

                self.cursor.execute("SELECT user_ID FROM users WHERE username=? AND user_ID!=?", (new_username, self.current_user_id))
                if self.cursor.fetchone():
                    raise ValueError("This username already exists. Please choose a different username.")

                # Update the current user's username in the database
                self.cursor.execute("UPDATE users SET username=? WHERE user_ID=?", (new_username, self.current_user_id))
                self.conn.commit()

                # Update the current_username attribute
                self.current_username = new_username

                messagebox.showinfo("Success", f"Your username has been updated to {self.current_username}!")
            else:
                raise ValueError("Please enter all required information.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def change_age_action(self, new_age):
        try:
            if new_age:
                # Check if new_age is a valid number
                if not new_age.isdigit():
                    raise ValueError("Please enter a valid number for your age.")

                age = int(new_age)
                if age < 16:
                    raise ValueError("You must be at least 16 years old to use the fitness tracker.")
                if age > 150:
                    raise ValueError("You must be between 16 and 150 years old to use the fitness tracker.")

                # Update the current user's age in the database
                self.cursor.execute("UPDATE users SET age=? WHERE user_ID=?", (age, self.current_user_id))
                self.conn.commit()

                # Update the current_age attribute
                self.current_age = age

                messagebox.showinfo("Success", f"Your age has been updated to {self.current_age}!")
            else:
                raise ValueError("Please enter all required information.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def log_out_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        log_out_button = Button(self.master, text="Log out", font=self.font3, command=self.log_out_action)
        log_out_button.pack(pady=100)

        back_button = Button(self.master, text="Back", font=self.font3, command=self.settings_page)
        back_button.pack(side=BOTTOM, pady=10)

    def log_out_action(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        self.close_database()
        self.conn = sqlite3.connect("log_in_system1.db")
        self.cursor = self.conn.cursor()
        self.exercise_count = 0
        self.food_count = 0
        self.main_login_page()

    # Other Functions:

    def update_date_time(self, time_label, day_label, date_label):  # OBJECTIVE 2.3
        if time_label.winfo_exists() and day_label.winfo_exists() and date_label.winfo_exists():
            time_string = strftime("%I:%M:%S %p")
            time_label.config(text=time_string)

            day_string = strftime("%A")
            day_label.config(text=day_string)

            date_string = strftime("%B %d, %Y")
            date_label.config(text=date_string)

            self.master.after(1000, lambda: self.update_date_time(time_label, day_label, date_label))

    def close_database(self):
        try:
            # Close the database connection
            if self.conn:
                self.conn.close()
                self.conn = None

            # Clear sensitive information
            self.current_user_id = None
            self.current_username = None
            self.current_age = None
            self.current_bodyweight = None

        except Exception as e:
            print(f"Error during cleanup: {e}")


if __name__ == "__main__":
    root = Tk()
    app = fitness_tracker(root)
    root.mainloop()