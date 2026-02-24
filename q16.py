import random

# Number Guessing Game with Best Score Tracking

best_score = None  # Track minimum attempts used to win

while True:
    secret_number = random.randint(1, 100)
    attempts_left = 7
    attempts_used = 0
    guessed_correctly = False

    print("\n=== NUMBER GUESSING GAME ===")
    print("I have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it!")

    while attempts_left > 0:
        guess = int(input("\nEnter your guess: "))
        attempts_used += 1
        attempts_left -= 1

        if guess == secret_number:
            print(f"🎉 Congratulations! You guessed it in {attempts_used} attempts.")
            guessed_correctly = True

            # Update best score
            if best_score is None or attempts_used < best_score:
                best_score = attempts_used
                print("🏆 New Best Score!")

            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        # Bonus: Hint if within 5
        if abs(guess - secret_number) <= 5:
            print("🔥 Very close!")

        if attempts_left > 0:
            print(f"Attempts remaining: {attempts_left}")

    if not guessed_correctly:
        print(f"\n❌ You've used all attempts. The number was {secret_number}.")

    if best_score is not None:
        print(f"Best Score (minimum attempts): {best_score}")

    play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing! Goodbye!")
        break