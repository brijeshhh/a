#gussing random number
import random

# Generate a random number between 1 and 100
secret_number = random.randrange(1, 100)

max_attempts = 4
attempts = 0

print("🎯 Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")
print(f"You have {max_attempts} attempts.\n")

while attempts < max_attempts:
    try:
        guess = int(input(f"Attempt {attempts + 1}: Enter your guess → "))

        # Validate range
        if guess < 1 or guess > 100:
            print("⚠️ Please enter a number between 1 and 100.\n")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"\n🎉 Congratulations! You guessed the correct number in {attempts} attempts.")
            break

        elif guess > secret_number:
            print("⬇️ Go backward (lower number)\n")

        else:
            print("⬆️ Go forward (higher number)\n")

    except ValueError:
        print("❌ Invalid input! Please enter a numeric value.\n")

else:
    print(f"❌ Game Over! You've used all attempts.")
    print(f"The correct number was: {secret_number}")
