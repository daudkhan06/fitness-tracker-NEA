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

You need **Python 3.9 or newer** with **Tk 8.6 or newer**, plus `bcrypt` (installed from `requirements.txt`).

### 1. Install Python

<details open>
<summary><b>macOS</b></summary>

Don't use the Python that comes with macOS (`/usr/bin/python3`). It ships with Tk 8.5, which is deprecated, prints a `DEPRECATION WARNING: The system version of Tk is deprecated` message, and can freeze when the window opens.

Install Python and Tk with [Homebrew](https://brew.sh):

```bash
brew update
brew install python python-tk
```

</details>

<details>
<summary><b>Windows</b></summary>

Download the latest Python from [python.org](https://www.python.org/downloads/). In the installer, tick **Add python.exe to PATH**, and leave **tcl/tk and IDLE** ticked (it is by default).

</details>

<details>
<summary><b>Linux</b></summary>

Install Python and Tkinter with your package manager, for example on Ubuntu/Debian:

```bash
sudo apt install python3 python3-venv python3-tk
```

</details>

### 2. Download the project

```bash
git clone https://github.com/daudkhan06/fitness-tracker-NEA.git
cd fitness-tracker-NEA
```

Or download the ZIP from GitHub (**Code → Download ZIP**), extract it, and open a terminal in that folder.

### 3. Create a virtual environment and install dependencies

**macOS**

```bash
/opt/homebrew/bin/python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

(On Intel Macs, use `/usr/local/bin/python3` instead of `/opt/homebrew/bin/python3`.)

**Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

When the virtual environment is active, your terminal prompt starts with `(.venv)`.

### 4. Check your setup

```bash
python -c "import tkinter, bcrypt; print('Tk', tkinter.TkVersion, '- ready')"
```

This should print `Tk 8.6` or higher. If it prints `Tk 8.5`, you are using macOS's built-in Python. Delete the `.venv` folder and repeat step 3 using the Homebrew Python path.

### 5. Run the application

```bash
python main.py
```

Each time you open a new terminal, activate the virtual environment first (`source .venv/bin/activate` on macOS/Linux, `.venv\Scripts\Activate.ps1` on Windows), then run `python main.py`.

### Troubleshooting

| Problem | Fix |
|---------|-----|
| `DEPRECATION WARNING: The system version of Tk is deprecated` | You're running macOS's built-in Python. Follow the macOS steps in 1 and 3. |
| The window never appears or the app freezes on macOS | Same cause: Tk 8.5. Use Homebrew's Python. |
| `ModuleNotFoundError: No module named 'bcrypt'` | The virtual environment isn't active, or dependencies weren't installed. Activate it and run `pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named '_tkinter'` | Tk isn't installed: `brew install python-tk` (macOS) or `sudo apt install python3-tk` (Linux). |
| `zsh: command not found: python` | Activate the virtual environment, or use `python3`. |
| Windows: `Activate.ps1 cannot be loaded because running scripts is disabled` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again. |

## Project Structure

```text
fitness-tracker-NEA/
├── main.py                     # Tkinter GUI and validation
├── database.py                 # SQLite storage (users, food logs, exercise logs)
├── requirements.txt
├── assets/
│   ├── icons/                  # App and toolbar icons (.gif used by the app, .png originals)
│   ├── images/exercises/       # Exercise icons
│   └── motivational_quotes.txt
├── data/                       # Created on first run, ignored by git
│   └── fitness_tracker.db
└── docs/
    ├── nea_report.docx         # NEA write-up
    ├── design/                 # Flowchart and table prototypes
    └── testing/                # Testing screenshots and videos
```

All paths are resolved relative to `main.py`, so the app can be launched from any directory.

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
- Press **Enter** to submit any form.

### 3. Home Screen

After logging in, the dashboard displays:

- Your username.
- Current time, day, and date.
- Daily calorie goal.
- Calories eaten today.
- Number of exercises logged today.
- Number of food and drink entries logged today.
- A randomly selected motivational quote.

### 4. Log Exercises

- Select **Log exercise**.
- Enter the name of the exercise completed.
- Press **Log** to record the exercise.
- Today's exercise count on the home screen will increase.

### 5. Log Food and Drinks

- Select **Log food/drink** (or the search icon) on the home screen.
- Enter the name of the food or drink.
- Enter the number of calories.
- Select **Log food/drink**.
- Today's food/drink count and calories eaten will increase.

### 6. Track Progress

- Select **My progress** from the home screen.
- Update your bodyweight and daily calorie goal, then press **Save**.
- Select the tick icon to see whether you have reached today's calorie goal.

### 7. Manage Your Profile

- Select the settings icon.
- Open **My profile** to view your personal information.
- Select **Change details** to update your username or age.
- Select **Log out** (in Settings) to return to the start screen.

## Input Validation

The application includes input validation to prevent invalid information from being entered.

| Input | Validation |
|-------|------------|
| Username | Between 4 and 10 characters |
| Password | Between 8 and 128 characters, a 72-byte bcrypt limit, and not the same as the username |
| Age | Between 16 and 150 years |
| Bodyweight | Between 30 and 150 kg |
| Calorie Goal | Between 1,500 and 10,000 calories |
| Recovery Passcode | Exactly 6 digits |
| Exercise Name | Between 3 and 20 characters |
| Food/Drink Name | Between 3 and 20 characters |
| Food/Drink Calories | Between 1 and 10,000 |

Error messages are displayed when invalid information is entered.

## Database

The application stores data locally in SQLite at `data/fitness_tracker.db`. The file is created automatically on first run and is excluded from git because it contains password hashes.

### `users`

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| username | TEXT | Unique, case-insensitive |
| password_hash | BLOB | bcrypt hash of the password |
| passcode_hash | BLOB | bcrypt hash of the six-digit recovery passcode |
| age | INTEGER | User's age |
| bodyweight_kg | REAL | Current bodyweight in kilograms |
| calorie_goal | INTEGER | Daily calorie goal |
| created_at | TEXT | When the account was created |

### `food_logs`

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| user_id | INTEGER | References `users.id` |
| food_name | TEXT | Name of the food or drink |
| calories | INTEGER | Calories in the item |
| logged_on | TEXT | Date logged (YYYY-MM-DD) |

### `exercise_logs`

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| user_id | INTEGER | References `users.id` |
| exercise_name | TEXT | Name of the exercise |
| logged_on | TEXT | Date logged (YYYY-MM-DD) |

### Security

- Passwords and passcodes are hashed using bcrypt before being stored.
- SQL queries use parameterised statements to reduce SQL injection risks.
- A login attempt limit helps protect against repeated password guessing.
- User information is retrieved using unique user IDs.
- An account is only saved once sign-up is fully complete, so no half-created accounts are left behind.

## Limitations

- The login attempt limit is held in memory, so it resets when the application is restarted.
- The application does not track calories burned during exercise.
- Food calories must be entered manually; there is no food database.
- The graphical interface is designed primarily for desktop use.

## Future Improvements

Potential improvements include:

- Tracking calories burned during exercise.
- Adding graphs to visualise bodyweight and fitness progress.
- Introducing daily and weekly activity summaries.
- Adding a searchable food database with nutritional information.

## Project Information

**Project:** Fitness Tracker NEA 2024

**Language:** Python

**Interface:** Tkinter

**Database:** SQLite3

**Purpose:** A-Level Computer Science Non-Exam Assessment (NEA)