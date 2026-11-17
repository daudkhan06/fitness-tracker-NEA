# Fitness Tracker NEA 2024

A desktop fitness tracking application developed using Python for my A-Level Computer Science Non-Exam Assessment (NEA).

The application allows users to create an account, securely log in, track exercises and food consumption, monitor their fitness progress, and manage their personal information through a graphical user interface (GUI).

## Features

- **User Authentication** - Create an account and securely log in using a username and password.
- **Password Security** - Passwords and passcodes are hashed using bcrypt.
- **Account Recovery** - Recover access to an account using a six-digit passcode.
- **Login Protection** - Temporarily restrict login attempts after five unsuccessful attempts.
- **Personalised Dashboard** - Displays the user's name, calorie goal, logged activities, and current date and time.
- **Exercise Logging** - Log completed exercises and track the total number recorded.
- **Food and Drink Logging** - Record food and drinks alongside their calorie values.
- **Progress Tracking** - View and update bodyweight and monitor fitness goals.
- **Profile Management** - View and update personal information, including username and age.
- **Motivational Quotes** - Displays randomly selected motivational quotes on the home screen.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| SQLite3 | Database for storing user information |
| bcrypt | Secure password and passcode hashing |
| random | Random motivational quote selection |
| time | Live clock and login attempt tracking |

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Fitness-Tracker.git
cd Fitness-Tracker
```

### 2. Install Dependencies

Ensure Python 3 is installed on your computer.

Install the required external library:

```bash
pip install bcrypt
```

The remaining libraries (Tkinter, SQLite3, random, and time) are included with most standard Python installations.

### 3. Run the Application

```bash
python main.py
```

Replace `main.py` with the actual filename of your Python script if different.

## Project Structure

```text
Fitness-Tracker/
│
├── main.py
├── fitness_icon.png
├── settings_icon.png
├── search_icon.png
├── tick_icon.png
├── motivational_quotes.txt
├── log_in_system1.db
└── README.md
```

**Note:** The SQLite database (`log_in_system1.db`) is automatically created when the application runs for the first time.

The image files and `motivational_quotes.txt` must be located in the same directory as the Python script.

## How to Use

### 1. Create an Account

- Launch the application.
- Select **Create an account**.
- Enter a username, password, and age.
- Provide your bodyweight and daily calorie goal.
- Create a six-digit recovery passcode.

### 2. Log In

- Enter your registered username and password.
- Alternatively, use the **Forgot password?** option to access your account using your recovery passcode.
- After five unsuccessful login attempts, further attempts are temporarily restricted for one hour.

### 3. Home Screen

After logging in, the dashboard displays:

- Your username.
- Current time, day, and date.
- Daily calorie goal.
- Number of exercises logged.
- Number of food and drink entries logged.
- A randomly selected motivational quote.

### 4. Log Exercises

- Select **Log exercise**.
- Enter the name of the exercise completed.
- Press **Log** to record the exercise.
- The total exercise count will increase.

### 5. Log Food and Drinks

- Select the search icon on the home screen.
- Enter the name of the food or drink.
- Enter the number of calories.
- Select **Log food/drink**.
- The total food and drink count will increase.

### 6. Track Progress

- Select **My progress** from the home screen.
- View your current bodyweight and calorie goal.
- Enter a new bodyweight to update your progress.
- Changes are saved to the database.

### 7. Manage Your Profile

- Select the settings icon.
- Open **My profile** to view your personal information.
- Select **Change details?** to update your username or age.
- Select **Log out** to return to the login screen.

## Input Validation

The application includes input validation to prevent invalid information from being entered.

| Input | Validation |
|-------|------------|
| Username | Between 4 and 10 characters |
| Password | Between 8 and 128 characters, with a 72-byte bcrypt limit |
| Age | Between 16 and 150 years |
| Bodyweight | Between 30 and 150 kg |
| Calorie Goal | Between 1,500 and 10,000 calories |
| Recovery Passcode | Exactly 6 digits |
| Exercise Name | Between 3 and 20 characters |
| Food/Drink Name | Between 3 and 20 characters |

Error messages are displayed when invalid information is entered.

## Database

The application uses SQLite3 to store user account information locally.

The database is named:

```text
log_in_system1.db
```

### Users Table

| Field | Data Type | Description |
|-------|-----------|-------------|
| user_ID | INTEGER | Unique identifier for each user |
| username | TEXT | Registered username |
| password | TEXT | Hashed account password |
| age | INTEGER | User's age |
| bodyweight | FLOAT | Current bodyweight in kilograms |
| calories | INTEGER | Daily calorie goal |
| passcode | TEXT | Hashed six-digit recovery passcode |

### Security

- Passwords and passcodes are hashed using bcrypt before being stored.
- SQL queries use parameterised statements to reduce SQL injection risks.
- A login attempt limit helps protect against repeated password guessing.
- User information is retrieved using unique user IDs.

## Limitations

- Exercise and food logging counts are stored in memory and reset when the user logs out or closes the application.
- Individual exercise and food entries are not permanently stored in the database.
- The application does not automatically calculate calories consumed or burned.
- The calorie goal completion screen does not currently verify whether the user has reached their goal.
- The application requires the necessary image files and motivational quotes text file to run correctly.
- The graphical interface is designed primarily for desktop use.

## Future Improvements

Potential improvements include:

- Permanently storing exercise and food logs in the database.
- Automatically calculating daily calorie intake.
- Tracking calories burned during exercise.
- Adding graphs to visualise bodyweight and fitness progress.
- Introducing daily and weekly activity summaries.
- Improving the graphical interface and window resizing.
- Adding a searchable food database with nutritional information.

## Project Information

**Project:** Fitness Tracker NEA 2024

**Language:** Python

**Interface:** Tkinter

**Database:** SQLite3

**Purpose:** A-Level Computer Science Non-Exam Assessment (NEA)