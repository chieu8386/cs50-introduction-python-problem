from pyfiglet import Figlet
import sys 
import random

figlet = Figlet()

fonts = figlet.getFonts()

#if Zero, output text in a random font
if len(sys.argv) == 1:
    selection = random.choice(fonts)
    figlet.setFont(font= selection)


# If Two, output text in a specified font
elif len(sys.argv) == 3:
    if sys.argv[1] != "-f": #True
        if sys.argv[1] != "--font":
            sys.exit("Invalid usage")

    if sys.argv[2] in fonts:
        figlet.setFont(font = sys.argv[2])
        
    else:
        sys.exit("Invalid usage")
    
    # if not valid font, display Error and exit
else:
    sys.exit("Invalid usage")
    
prompt = input("Input: ")

print(f" Output: {figlet.renderText(prompt)}")
    






