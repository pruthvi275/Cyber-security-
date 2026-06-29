import re
from flask import Flask, render_template, request

app = Flask(__name__)

def check_password_strength(password):

    score = 0
    common_passwords = [
    "123456",
    "12345678",
    "password",
    "admin",
    "qwerty",
    "welcome",
    "letmein",
    "abc123",
    "iloveyou",
    "000000"
]
    feedback = []

    # Length Check
    if len(password) >= 8:
        score += 20
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase Letter
    if re.search(r"[A-Z]", password):
        score += 20
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Lowercase Letter
    if re.search(r"[a-z]", password):
        score += 20
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if re.search(r"\d", password):
        score += 20
    else:
        feedback.append("Add at least one number (0-9).")

    # Special Character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
    else:
        feedback.append("Add at least one special character (!,@,#,$,%,&, etc.).")

    if score <= 20:
        strength = "Very Weak"
        color = "red"

    elif score <= 40:
        strength = "Weak"
        color = "red"

    elif score <= 60:
        strength = "Medium"
        color = "orange"

    elif score <= 80:
        strength = "Strong"
        color = "green"

    else:
        strength = "Very Strong"
        color = "green"

    if score <= 20:
        crack_time = "A Few Seconds"

    elif score <= 40:
        crack_time = "A Few Minutes"

    elif score <= 60:
        crack_time = "A Few Hours"

    elif score <= 80:
        crack_time = "Several Years"

    else:
        crack_time = "Millions of Years"

    if password.lower() in common_passwords:
        feedback.insert(0, "⚠️ This is a very common password. Please choose a stronger password.")
        score = min(score, 20)
        strength = "Very Weak"
        color = "red"

    return {
        "score": score,
        "strength": strength,
        "color": color,
        "feedback": feedback,
        "crack_time": crack_time
    }

@app.route("/", methods=["GET", "POST"])
def index():

    result = None

    if request.method == "POST":

        password = request.form.get("password")

        if password:
            result = check_password_strength(password)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)