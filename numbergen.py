#this project I want to learn to program in python!
#this is a command line number guessing game 


import random #this is the library used for python to generate random numbers 
print("welcome to randomacinator")


while True:
        first_input = input("Would you like to play the game?")
        if first_input == "Yes":
            break
        if first_input == "No": 
         print("Okay. We will not play the game. ")
        else:
            print("Invalid! Please enter something else.")

    #we need to also check the user input 
    # what if user types something other than "No" or "yes"
    #we need to make it a menu as if user says No the game will not be played
user_input = input("Guess a number between 1 - 100:")
v = random.randrange(1,101) 
#range(start, end)
#produces → end - start numbers
#What we stated here is store the random generated number with the parameters in parenthesis
#1 through 100 but never 100 bc it ends at 100
#end number 100 - start number 1 = 100 so only ranadom numbers 1 - 100
print ( v) #this will print that random generated number
print("Is the number I guessed.")





















