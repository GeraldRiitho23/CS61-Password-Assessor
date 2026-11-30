import string

def _check_length(password):
    return len(password) >= 8

def _check_number(password):
    return any(char.isdigit() for char in password)

def _check_symbol(password):
    return any(char in string.punctuation for char in password)

def _is_compromised(password):
    compromised_passwords = ["password", "qwerty", "password123"]
    return password.lower() in compromised_passwords

def evaluate_password(password):
    if _is_compromised(password):
        return "Compromised", 0, ["This password is known to be compromised."]

    score = 0
    details = []

    if _check_length(password):
        score += 1
    else:
        details.append("Must be at least 8 characters")

    if _check_number(password):
        score += 1
    else:
        details.append("Must include at least one number")

    if _check_symbol(password):
        score += 1
    else:
        details.append("Must include at least one symbol")

    if score <= 1:
        strength = "Weak"
    elif score == 2:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, details
