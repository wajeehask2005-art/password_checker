# Password Strength Checker

A beginner-friendly Python + Flask project with an HTML/CSS frontend.

## Features
- Checks password length (8 or more characters)
- Checks uppercase and lowercase letters
- Checks numbers and special characters
- Shows Weak, Medium, or Strong
- Gives suggestions to improve the password
- Includes a show/hide password button

## Project structure

```text
password_strength_checker/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run the project

1. Install Python 3 if it is not already installed.
2. Open this project folder in VS Code.
3. Open the VS Code terminal in this folder.
4. (Recommended) Create and activate a virtual environment:

   Windows:
   ```bash
   py -m venv venv
   venv\\Scripts\\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```

6. Start the app:
   ```bash
   python app.py
   ```

7. Open the local address shown in the terminal, usually:
   `http://127.0.0.1:5000`

## Important note
This is an educational demo, not a production password-security service. Do not enter a real or reused password. The app does not save passwords, but the development server is not intended for public deployment.
