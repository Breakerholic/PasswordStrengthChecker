import re
import getpass  # Password hidden input

def check_password_strength(password):
    # Criteria
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[^\w\s]", password) is None  # Non-alphanumeric character

    errors = [length_error, digit_error, uppercase_error, lowercase_error, symbol_error]
    score = 5 - sum(errors)

    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Moderate"
    elif score == 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, errors

def main():
    print("==== Password Strength Checker ====")
    # Hidden input
    password = getpass.getpass("Enter your password: ")
    strength, errors = check_password_strength(password)
    print(f"\nPassword Strength: {strength}\n")

    # Detailed feedback
    if any(errors):
        print("Suggestions to improve:")
        suggestions = [
            "Make it at least 8 characters long",
            "Add at least one digit",
            "Add at least one uppercase letter",
            "Add at least one lowercase letter",
            "Add at least one special character (!@#$%^&* etc.)"
        ]
        for idx, err in enumerate(errors):
            if err:
                print(f"- {suggestions[idx]}")

if __name__ == "__main__":
    main()