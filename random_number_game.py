import random
import sys

# Input Level Number and check condition
while True:
    level = input("Level: ")
    if level.isdigit():
        level_number = int(level)
        if level_number > 0:
            break
# Create random number from 1 to level_number        
random_number = random.randint(1, level_number)

# Input Guess Number and check condition
while True:
    guess = input("Guess: ")
    if not guess.isdigit():
        continue
    guess_number = int(guess)
    if guess_number <= 0:
        continue
    ## Compare and check condition        
    if guess_number < random_number:
        print ("Too small")
        
    elif guess_number > random_number:
        print ("Too large")
        
    else:
        sys.exit("Just right!")
        
