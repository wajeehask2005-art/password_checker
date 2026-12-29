from flask import Flask, render_template, request

app = Flask(__name__)

def check_password_strength(password):
    suggestions = []
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter (A-Z).")

    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter (a-z).")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add at least one number (0-9).")

    if any(not char.isalnum() and not char.isspace() for char in password):
        score += 1
    else:
        suggestions.append("Add a special character, such as @, #, or $.")

    if not password:
        strength = ""
    elif score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions, score


@app.route("/", methods=["GET", "POST"])
def home():
    strength = None
    suggestions = []
    score = 0

    if request.method == "POST":
        password = request.form.get("password", "")
        strength, suggestions, score = check_password_strength(password)

    return render_template(
        "index.html",
        strength=strength,
        suggestions=suggestions,
        score=score
    )


if __name__ == "__main__":
    app.run(debug=True)
