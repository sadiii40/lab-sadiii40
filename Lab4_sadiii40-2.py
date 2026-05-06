import random

#Pick random number between 1 and 15
number = random.randint(1, 15)

#Hangman drawings for wrong guesses
hangman = [
"""
 _______
|       |
|       
|      
|      
|
""",
"""
 _______
|       |
|       O
|      
|      
|
""",
"""
 _______
|       |
|       O
|       |
|      
|
""",
"""
 _______
|       |
|       O
|      /|
|      
|
""",
""" _______
|       |
|       O
|      /|\\
|      
|
""",
"""
 _______
|       |
|       O
|      /|\\
|      /
|
""",
"""
 _______
|       |
|       O
|      /|\\
|      / \\
|
"""
]

#Counter for wrong guesses
wrong = 0
print("Guess the number between 1 and 15!")

#Main loop
while wrong < len(hangman):
    guess = input("Your guess:")

    #Check if input is the number
    if not guess.isdigit():
        #Tell user to type the number
        print("Enter a number!")
        continue        #Go back to asking for input

    guess = int(guess)      #Convert string input to integer
    if guess == number:
        print("YAYYY!!🎉 You got it!")
        break           #End the game

    wrong+=1            #Increment of wrong guess counter

    #Give feedback
    if guess < number:
        print("Too low!")
    else:
        print("Too high!")

    # Show hangman stage for wrong guesses
    print(hangman[wrong-1])
else:
    #If players is out of guesses
    print (f"GAME OVER!😭 The number was {number}.")
