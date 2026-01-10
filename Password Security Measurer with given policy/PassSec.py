import string

def check_password(password):
    score = 0
    feedback =[]

    #Criteria 1: Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password is too short, must be at least 8 characters");

    #Criteria 2: Numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Password must contain at least 1 number")

    #Criteria 3: Special Characters
    special_chars = string.punctuation
    if any(char in special_chars for char in password):
        score += 1
    else:
        feedback.append("Password must contain at least 1 special character")

    #Critera 4: Uppercase Letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Password must contain at least 1 uppercase letter")

    #Critera 5: LowerCase Letters
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Password must contain at least 1 lowercase letter")

    return score, feedback


def main():
    print("-------------------PASSWORD SECURITY MEASUREMENT-------------------")
    user_password = input("Enter your password: ")

    strength, feedback = check_password(user_password)

    print("\n------Results------")

    if strength == 5:
        print("Strength: Strong")
    elif strength >= 3:
        print("Strength: Medium")
    else:
        print("Strength: Weak")

    if feedback:
        print("\nSuggestions:")
        for feedback in feedback:
            print(feedback)

if __name__ == "__main__":
    main()