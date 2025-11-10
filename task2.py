"""
Task-02: Create a Guessing Game
Build a program that generates a random number and challenges the user to guess it.
"""

import random

def get_difficulty_level():
    """Get difficulty level from user"""
    print("\n" + "="*50)
    print("    SELECT DIFFICULTY LEVEL")
    print("="*50)
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-500)")
    print("="*50)

    while True:
        choice = input("Enter your choice (1-3): ").strip()
        if choice == '1':
            return 50, "Easy"
        elif choice == '2':
            return 100, "Medium"
        elif choice == '3':
            return 500, "Hard"
        else:
            print("Invalid choice! Please enter 1-3.")

def play_game():
    """Main game logic"""
    print("\n" + "="*50)
    print("    WELCOME TO THE GUESSING GAME!")
    print("="*50)

    max_number, difficulty = get_difficulty_level()
    secret_number = random.randint(1, max_number)
    attempts = 0
    guessed = False

    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print("Can you guess it?\n")

    while not guessed:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > max_number:
                print(f"Please enter a number between 1 and {max_number}!")
                continue

            if guess < secret_number:
                print("❌ Too low! Try again.")
            elif guess > secret_number:
                print("❌ Too high! Try again.")
            else:
                guessed = True
                print(f"\n🎉 Correct! The number was {secret_number}!")
                print(f"You guessed it in {attempts} attempts!")
                print(f"Difficulty: {difficulty}")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

def main():
    """Main program loop"""
    while True:
        play_game()
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes' and play_again != 'y':
            print("Thank you for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
