import random

filename = "NGG.txt"

try:
    with open(filename, "r")as file:
        highscore = int(file.read().strip())
except(FileNotFoundError, ValueError):
    highscore = None


while True:
    secret = random.randint(1, 10)
    count = 0 
    
    while True:
            try:
                guess = int(input("Enter a guess between 1 and 10\n: "))
                count += 1
                if guess > secret:
                    print("Too high")
                elif guess < secret:
                    print("Too low")
                else:
                    print(f"You guessed correctly! The number was {secret}. It took you {count} guesses.")
                    

                    if highscore is None or count < highscore:
                        highscore = count
                        with open(filename, "w") as file:
                            file.write(str(highscore))
                            print(f"You have a new HighScore! highscore: {highscore} guesses")
                    else:
                        print(f"HighScore is still {highscore} guesses")

                    break
            except ValueError:
                print("Invalid guess, please enter a number between 1 and 10")

    play_again = input("Would you like to play again?\n: ")
    if play_again != "yes":
        print("Goodbye")
        break

    
        