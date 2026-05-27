import random

def main():
    # Get level
    level = get_level()
    score = 0
    # Check 10 math
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        answer = x + y
        tries = 0
        while tries < 3:
            try: 
                user_answer = input(f"{x} + {y} = ")
                if int(user_answer) == answer:
                    score += 1
                    break
                else:
                    print ("EEE")
                    tries += 1
            except ValueError:
                print ("EEE")
                tries +=1
            if tries == 3:
                print (f"{x} + {y} = {answer}")
    print(f"Score: {score}")
    
    

# Level choice and check condition level in 1,2,3
def get_level():
    while True:
        level = input("Level: ")
        if level in ["1", "2", "3"]:
            return int(level)
 
def generate_integer(level):
    if level not in [1, 2, 3]:
        raise ValueError
    if level == 1:
        return random.randint(0,9)
    
    lower = 10**(level -1)
    upper = (10**level) -1
    return random.randint(lower, upper)

if __name__ == "__main__":
    main()

