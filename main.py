from strengthcheck import check_strength
from breach_checker import check_breach

def main():
    print("🔐 Password Strength Checker & Breach Alert Tool 🔐")
    print("-" * 50)

    password = input("Enter a password to test: ")

    print("\n📊 Checking password strength...")
    strength, feedback = check_strength(password)

    print(f"Password Strength: {strength}")

    if feedback:
        print("Suggestions:")
        for item in feedback:
            print(f"- {item}")

    print("\n🔍 Checking breach status...")
    breach_result = check_breach(password)
    print(breach_result)

    print("\n✅ Analysis complete. Use strong & unique passwords!")

if __name__ == "__main__":
    main()
