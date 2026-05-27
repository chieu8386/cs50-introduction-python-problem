def main():
    answer = input("What is the great question of your life, the university, everything?")
    answer = answer.lower().strip()
    if answer in ["42", "forty two", "forty-two"]: #if answer == "42" or answer == "forty-two" or answer == "forty two":
        print ("YES")
    else:
        print ("NO")
        
main()