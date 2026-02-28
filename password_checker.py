import re

def check_password(password):

    score = 0

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        print("❌ Password should be at least 8 characters")

    # Uppercase Check
    if re.search("[A-Z]", password):
        score += 1
    else:
        print("❌ Add uppercase letters")

    # Lowercase Check
    if re.search("[a-z]", password):
        score += 1
    else:
        print("❌ Add lowercase letters")

    # Number Check
    if re.search("[0-9]", password):
        score += 1
    else:
        print("❌ Add numbers")

    # Special Character Check
    if re.search("[@#$%^&*!]", password):
        score += 1
    else:
        print("❌ Add special characters (@#$%^&*!)")

    print("\nPassword Score:", score,"/5")

    # Strength Rating
    if score == 5:
        print("✅ Strong Password 🔐")

    elif score >=3:
        print("⚠️ Medium Password")

    else:
        print("❌ Weak Password")


print("====== PASSWORD COMPLEXITY CHECKER ======")

password = input("Enter Password: ")

check_password(password)
