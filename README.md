Fitness Tracker NEA 2024

A desktop fitness tracker built with Python and Tkinter for a Computer Science NEA project. Users can create an account, record exercises and food or drinks, set a calorie goal, and update their profile information.

Features

• Create an account with a username, password, and age.
• Log in with a password or use a six-digit passcode through the Forgot password? screen.
• Store user details in a local SQLite database.
• Hash passwords and passcodes using bcrypt.
• Limit failed login attempts to five, with a one-hour lockout.
• Enter a starting bodyweight and daily calorie goal.
• Log exercises and food or drinks, with counters displayed on the home screen.
• View and update bodyweight in My progress.
• View profile information and change username or age.
• Display the current time, day, date, and a random motivational quote.
• Log out of the application.

Requirements

• Python 3
• bcrypt package
• Tkinter (usually included with Python; may need to be installed separately on Linux)
• SQLite3 (included with Python)

Install the external dependency:

python -m pip install bcrypt

Project Files

Keep these files in the same folder:

Fitness-Tracker/
├── fitness_tracker.py
├── fitness_icon.png
├── settings_icon.png
├── search_icon.png
├── tick_icon.png
├── motivational_quotes.txt
└── README.md

The program creates log_in_system1.db automatically when first run.

motivational_quotes.txt should contain one quote per line.

How to Run

1. Download or clone the project and open its folder.
2. Install bcrypt using the command above.
3. Make sure the image files and motivational_quotes.txt are present.
4. Run the application:

python fitness_tracker.py

Replace fitness_tracker.py with the actual filename if different.

How to Use

1. Select Create an account and enter a username, password, and age.
2. Enter your bodyweight and calorie goal.
3. Create a six-digit passcode.
4. Continue to the home screen.
5. Use Log exercise to record an exercise, or the search icon to log food or drinks.
6. Select My progress to view your details or update your bodyweight.
7. Use the settings icon to access your profile or log out.

Returning users can log in with their username and password.

Input Validation

|Field                 |Validation                                                         |
|----------------------|-------------------------------------------------------------------|
|Username              |4–10 characters                                                    |
|Password              |8–128 characters; must differ from username; maximum 72 UTF-8 bytes|
|Age                   |16–150 years                                                       |
|Bodyweight            |30–150 kg                                                          |
|Calorie goal          |1,500–10,000 calories                                              |
|Passcode              |Exactly six digits                                                 |
|Exercise name         |3–20 characters                                                    |
|Food or drink name    |3–20 characters                                                    |
|Food or drink calories|Positive whole number                                              |

Invalid entries produce an error message.

Technologies Used

• Python: Application logic
• Tkinter: Graphical user interface
• SQLite3: Local storage of account and profile information
• bcrypt: Password and passcode hashing
• random: Selection of motivational quotes
• time: Live clock and login-attempt timing

Known Limitations

• Exercise and food/drink counters are stored in memory, so they reset when the application restarts or the user logs out.
• Food/drink calorie values are validated but are not added to a running calorie total.
• The completion screen displays a congratulatory message without checking whether the calorie goal was reached.
• The login-attempt lockout is held in memory rather than stored per account, so restarting the application resets it.
• The passcode login does not actually reset the account password.
• The application requires its image and quote files to be available in the working directory.

Project Purpose

This project was developed as part of a 2024 Computer Science Non-Exam Assessment (NEA) to demonstrate GUI development, input validation, database integration, authentication, and event-driven programming in Python.