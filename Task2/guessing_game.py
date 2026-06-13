import random

def play_game():
    print("\n===== Number Guessing Game =====")

    print("\nSelect Difficulty Level")
    print("1. Easy (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard (1 - 200)")

    difficulty = input("Enter your choice (1/2/3): ")

    if difficulty == "1":
        limit = 50
    elif difficulty == "2":
        limit = 100
    elif difficulty == "3":
        limit = 200
    else:
        print("Invalid choice! Defaulting to Medium.")
        limit = 100

    secret_number = random.randint(1, limit)
    attempts = 0

    print(f"\nI have selected a number between 1 and {limit}.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too Low! Try again.")

            elif guess > secret_number:
                print("Too High! Try again.")

            else:
                print("\n🎉 Congratulations!")
                print(f"You guessed the number in {attempts} attempts.")
                break

        except ValueError:
            print("Please enter a valid number!")

while True:
    play_game()

    choice = input("\nDo you want to play again? (y/n): ").lower()

    if choice != 'y':
        print("\nThank you for playing!")
        break