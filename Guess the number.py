import random

def guess_the_number():
    """
    A simple "Guess the Number" game for beginners.
    """
    
    # 1. Computer chooses a random number
    # We set the range from 1 to 20
    secret_number = random.randint(1, 20)
    
    # 2. Initialize guess counter and user guess variable
    guesses_taken = 0
    # Set initial guess to a value that ensures the loop starts (e.g., -1)
    guess = 0 

    print("Hello! What's your name?")
    name = input()

    print(f"Well, {name}, I am thinking of a number between 1 and 20.")

    # 3. Main game loop
    # The loop runs until the user guesses the correct number
    while guess != secret_number:
        # Increase the counter
        guesses_taken += 1
        
        # Get user input and ensure it's a valid integer
        try:
            print("Take a guess:")
            guess = int(input())
        except ValueError:
            print("That's not a valid number! Please try again.")
            # Decrease counter so only valid guesses are counted
            guesses_taken -= 1 
            continue 

        if guess < secret_number:
            print("Your guess is too low.")
        elif guess > secret_number:
            print("Your guess is too high.")
            

    if guess == secret_number:
        print(f"\nGood job, {name}! You guessed my number ({secret_number}) in {guesses_taken} guesses! 🎉")

if __name__ == "__main__":
    guess_the_number() 