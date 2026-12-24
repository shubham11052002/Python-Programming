import random

def playGame():
    lucky_number = random.randint(1,50)
    count = +1
    while count < 5:
        user_number = int(input("Guess your Lucky number "))

        if user_number == lucky_number:
            print("You Won. game Over🥰")
            break;
        
        elif user_number < lucky_number:
            print("Your guess is to Low😊")
        else:
            print("To High🫩")
        print("Attempts left:", 10 - count)
        
    else:
        print("Game Over! 😢")
        print("Lucky number was:", lucky_number)

print("Welcome to Lucky Number Game!")
playGame();
print("Thank you for playing the game!")