
import secrets
import string

print("=== RANDOM PASSWORD GENERATOR ===")

length = int(input("Enter password length: "))

numbers = input("Include numbers? (yes/no): ")
symbols = input("Include special characters? (yes/no): ")

characters = string.ascii_letters

if numbers == "yes":
    characters += string.digits

if symbols == "yes":
    characters += string.punctuation

if length < 8:
    print("Password must be at least 8 characters!")

else:
    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    print("Generated Password:", password)


