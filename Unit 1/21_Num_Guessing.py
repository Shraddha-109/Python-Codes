secret_number = 27 
guess = 0 

while guess != secret_number: 
    guess = int(input("Guess the number (1 to 100): ")) 
    if guess > secret_number: 
        print("Too high! Try again.") 
    elif guess < secret_number: 
        print("Too low! Try again.") 
    else: 
        print("Correct! You guessed the number.") 