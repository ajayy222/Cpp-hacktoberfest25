import random

def guess_the_number():
    print("\n🎮 Welcome to Guess the Number!")
    print("I’m thinking of a number between 1 and 50...")
    number = random.randint(1, 50)
    attempts = 0

    while True:
        guess = input("Your guess: ").strip()
        if not guess.isdigit():
            print("❌ Please enter a valid number!")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number:
            print("🔼 Too low! Try again.")
        elif guess > number:
            print("🔽 Too high! Try again.")
        else:
            print(f"✅ Correct! The number was {number}. You guessed it in {attempts} tries!\n")
            break
