"""Practical 17: Rule-based eligibility checker (simplified India-style rules)."""

def check(age, citizen, passed_test):
    return {
        "Voting": age >= 18 and citizen,
        "Driving licence (gear vehicle)": age >= 18 and passed_test,
        "Employment (adult)": age >= 18,
    }

if __name__ == "__main__":
    try:
        age = int(input("Age: "))
    except ValueError:
        raise SystemExit("Age must be a whole number")
    citizen = input("Indian citizen? (y/n): ").strip().lower() == "y"
    test = input("Passed driving test? (y/n): ").strip().lower() == "y"
    for name, ok in check(age, citizen, test).items():
        print(f"{name}: {'Eligible' if ok else 'Not eligible'}")
