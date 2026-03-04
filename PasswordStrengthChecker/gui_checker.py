import tkinter as tk
import re

def check_password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    errors = [length_error, digit_error, uppercase_error, lowercase_error, symbol_error]
    score = 5 - sum(errors)

    # Strength label
    if score == 5:
        strength = "Very Strong"
        color = "green"
    elif score == 4:
        strength = "Strong"
        color = "light green"
    elif score == 3:
        strength = "Moderate"
        color = "yellow"
    elif score == 2:
        strength = "Weak"
        color = "orange"
    else:
        strength = "Very Weak"
        color = "red"

    return strength, color, errors

def on_check():
    pwd = entry.get()
    strength, color, errors = check_password_strength(pwd)

    strength_label.config(text=f"Strength: {strength}", fg=color)

    # Show suggestions
    suggestions_text = ""
    if any(errors):
        suggestions = [
            "Make it at least 8 characters long",
            "Add at least one digit",
            "Add at least one uppercase letter",
            "Add at least one lowercase letter",
            "Add at least one special character (!@#$%^&* etc.)"
        ]
        for idx, err in enumerate(errors):
            if err:
                suggestions_text += f"- {suggestions[idx]}\n"

    suggestion_label.config(text=suggestions_text)

# GUI
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("500x300")

label = tk.Label(root, text="Enter Password:")
label.pack(pady=10)
entry = tk.Entry(root, show="*", width=35)
entry.pack(pady=5)

button = tk.Button(root, text="Check Strength", command=on_check)
button.pack(pady=10)

strength_label = tk.Label(root, text="Strength: ", font=("Helvetica", 14))
strength_label.pack(pady=5)

suggestion_label = tk.Label(root, text="", justify="left")
suggestion_label.pack(pady=5)

root.mainloop()