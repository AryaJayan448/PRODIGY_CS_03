import re


# --------------------------------------------------
#   Password Complexity Checker
#   This tool checks how strong your password is
#   based on 6 different security criteria and
#   gives you a score with helpful suggestions.
# --------------------------------------------------


def check_password_strength(password):
    # We will give a score out of 6
    # and collect good points and suggestions
    score = 0
    good_points = []
    improvements = []

    # Check 1: Is the password at least 8 characters long?
    if len(password) >= 8:
        score += 1
        good_points.append("Good length - 8 or more characters")
    else:
        improvements.append("Too short - use at least 8 characters")

    # Check 2: Is it even longer? 12+ is much better
    if len(password) >= 12:
        score += 1
        good_points.append("Great length - 12 or more characters")
    else:
        improvements.append("Try using 12 or more characters for extra strength")

    # Check 3: Does it have uppercase letters like A, B, C?
    if re.search(r'[A-Z]', password):
        score += 1
        good_points.append("Contains uppercase letters")
    else:
        improvements.append("Add uppercase letters - for example A, B, or C")

    # Check 4: Does it have lowercase letters like a, b, c?
    if re.search(r'[a-z]', password):
        score += 1
        good_points.append("Contains lowercase letters")
    else:
        improvements.append("Add lowercase letters - for example a, b, or c")

    # Check 5: Does it have numbers like 1, 2, 3?
    if re.search(r'\d', password):
        score += 1
        good_points.append("Contains numbers")
    else:
        improvements.append("Add numbers - for example 1, 2, or 3")

    # Check 6: Does it have special characters like @, #, $?
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
        good_points.append("Contains special characters")
    else:
        improvements.append("Add special characters - for example @, #, or $")

    # Now decide the overall strength based on the score
    if score <= 2:
        strength = "WEAK"
        message = "This password is very easy to guess. Please improve it right away."
    elif score <= 4:
        strength = "MODERATE"
        message = "This password is decent but could be a lot stronger."
    elif score == 5:
        strength = "STRONG"
        message = "Good job! Just one more improvement would make it perfect."
    else:
        strength = "VERY STRONG"
        message = "Excellent! This password is very secure. Well done!"

    return score, strength, message, good_points, improvements


def show_strength_bar(score):
    # Show a simple visual bar so the user can
    # understand the score at a quick glance
    total = 6
    filled = score
    empty = total - filled
    bar = "█" * filled + "░" * empty
    print(f"\n   Strength : [{bar}] {score} out of {total}")


def main():
    print("=" * 55)
    print("         PASSWORD COMPLEXITY CHECKER")
    print("   See how secure your password really is")
    print("=" * 55)
    print("\nWelcome! Type in any password and this tool")
    print("will tell you exactly how strong it is and")
    print("what you can do to improve it.")

    while True:
        print("\n" + "-" * 55)
        print("What would you like to do?")
        print("  1. Check a password")
        print("  2. Exit")
        print("-" * 55)

        choice = input("Your choice (1 or 2): ").strip()

        if choice == '2':
            print("\nStay safe and always use strong passwords!")
            print("Goodbye!")
            break

        elif choice != '1':
            print("\nThat is not a valid option. Please enter 1 or 2.")
            continue

        print("\nEnter the password you want to check.")
        print("Do not worry - we never save or share it.")
        password = input("Password: ")

        if len(password) == 0:
            print("\nYou did not enter anything. Please try again.")
            continue

        print("\nAnalyzing your password...")
        score, strength, message, good_points, improvements = check_password_strength(password)

        print("\n" + "=" * 55)
        print(f"   Result  : {strength}")
        print("=" * 55)

        show_strength_bar(score)

        print(f"\n   {message}")

        if good_points:
            print("\n   What is good about your password:")
            for point in good_points:
                print(f"      - {point}")

        if improvements:
            print("\n   How you can make it stronger:")
            for tip in improvements:
                print(f"      - {tip}")
        else:
            print("\n   Perfect! No improvements needed.")

        print("\n   Example of a very strong password:")
        print("   MyPassword#2026  (mix of everything)")
        print("=" * 55)


if __name__ == "__main__":
    main()