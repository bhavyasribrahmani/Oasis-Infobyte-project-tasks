import random
import string

print("=" * 60)
print("           Secure Password Generator")
print("=" * 60)

print("\nThis program generates strong random passwords.")
print("You can choose the password length and character types.\n")

try:
    length = int(input("Enter password length (minimum 6): "))

    if length < 6:
        print("Password length should be at least 6 characters.")
        exit()

    include_lowercase = input("Include lowercase letters? (yes/no): ").lower()
    use_uppercase = input("Include uppercase letters? (yes/no): ").lower()
    use_numbers = input("Include numbers? (yes/no): ").lower()
    use_symbols = input("Include symbols? (yes/no): ").lower()

    characters = ""

    if include_lowercase == "yes":
        characters += string.ascii_lowercase

    if use_uppercase == "yes":
        characters += string.ascii_uppercase

    if use_numbers == "yes":
        characters += string.digits

    if use_symbols == "yes":
        characters += string.punctuation

    if not characters:
        print("You must select at least one character type.")
        exit()

    password = ''.join(random.choice(characters) for _ in range(length))

    print("\n" + "=" * 60)
    print("Generated Password")
    print("=" * 60)
    print(password)

    strength = "Weak"

    if length >= 8:
        strength = "Moderate"

    if (
        length >= 12
        and use_uppercase == "yes"
        and use_numbers == "yes"
        and use_symbols == "yes"
    ):
        strength = "Strong"

    print(f"\nPassword Strength: {strength}")

    print("\nSecurity Tips:")
    print("- Do not share your password.")
    print("- Use different passwords for different accounts.")
    print("- Change passwords periodically.")

except ValueError:
    print("Please enter a valid number.")