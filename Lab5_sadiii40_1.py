"""
Program Name: Lab 3- Dice Rolling Terms
Author: Sadi
Purpose: Roll two dice, display each die, total, and the corresponding term based on a predefined table. 
Includes a loop to continue rolling until the user chooses to quit.
Date: 2026-02-14
"""
import random   #random module for dice rolls

def dice_term(d1, d2):
    total = d1 + d2       #calculate total of two dice

#checking each special case using conditional statements 
    if d1 == 1 and d2 == 1:
        return "Snake Eyes"
    elif (d1 == 1 and d2 == 2) or (d1 == 2 and d2 == 1):
        return "Ace Caught a Deuce"
    elif (d1 ==2 and d2 == 2):
        return "Little Joe from Kokomo"
    elif (d1 == 1 and d2 == 4) or (d1 == 4 and d2 == 1):
        return "Little Pheobe"
    elif (d1 == 2 and d2 == 3) or (d1 == 3 and d2 == 2):
        return "Little Pheobe"
    elif (d1 == 3 and d2 == 3):
        return "Jimmy Hicks from the Sticks"
    elif (d1 == 6 and d2 == 1) or (d1 == 1 and d2 == 6):
        return "Six Ace"
    elif (d1 == 4 and d2 == 4):
        return "Eighter from Decatur"
    elif (d1 == 3 and d2 == 6) or (d1 == 6 and d2 == 3):
        return "Nina from Pasadena"
    elif (d1 == 4 and d2 == 5) or (d1 == 5 and d2 == 4):
        return "Nina from Pasadena"
    elif (d1 == 5 and d2 == 5):
        return "Puppy Paws"
    elif (d1 == 6 and d2 == 5) or (d1 == 5 and d2 == 6):
        return "Six Five no Jive"
    elif (d1 == 6 and d2 == 6):
        return "Boxcars"
    else:
        return "No special term"

    
#Main function to run the game
def main():
    print ("Welcome to Dice Rolling Terms Game!!")

    #Loop for multiple dice rolls until the user quits
    while True:
        #Generate random dice roll between 1 and 6
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)

        #Display results
        print(f"\nDice 1:{d1}, Dice 2: {d2}")
        print(f"Total: {d1 + d2}")
        print(f"Term: {dice_term(d1, d2)}")

        #Ask if they want to roll again
        choice = input("\nRoll again? (y/n): ").lower()
        if choice == 'y':
            continue    #Go back and roll again
        else:
            print("Thank you for playing!")
            break            #Exit the loop if user don't want to continue

main()