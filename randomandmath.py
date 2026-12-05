import random
playing=True
print("Welcome to the number guessing game!")
print("You will have to guess a number between 0 and 9.")
while playing is True:
    number=str(random.randint(0,9))
    guess=input("Enter a number between 0 and 9: ")
    if guess==number:
        print("You have guessed the number correctly!")
        
        again=input("Do you want to play again? (yes/no): ")
        break
        if again=="no":
            print("Thanks for playing!")
            playing=False
        else:
            playing=True
    else:
        print("Incorrect guess. Try again.")
        
        
    