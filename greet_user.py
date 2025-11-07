# PSEUDOCODE:
# -------------------------
# 1. Prompt the user for their name.
# 2. If no name is entered, print a goodbye message and exit.
# 3. Greet the user by name.
# 4. Prompt for age (optional).
# 5. If age provided and valid, respond with a short message; otherwise handle invalid input.
# -------------------------

def main():
    name = input("What's your name? ").strip()
    if not name:
        print("You didn't enter a name. Goodbye!")
        return

    print(f"Hello, {name}!")

    age_input = input("How old are you? (press Enter to skip) ").strip()
    if not age_input:
        print("No problem — nice to meet you!")
        return

    try:
        age = int(age_input)
        print(f"Nice — {age} years young!")
    except ValueError:
        print("That's not a valid age, but nice to meet you!")

if __name__ == "__main__":
    main()