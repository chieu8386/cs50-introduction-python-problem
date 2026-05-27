import inflect

p = inflect.engine()
names = []

while True:
    try:
        name = input ("Name: ").strip().title()
        if not name:
            continue
        if any(char.isdigit() for char in name):
            print("Input only character, not inlcude digit or digit")
            continue
        names.append(name)
    
    except EOFError:
        break

say_adieu = p.join(names, conj = 'and')

print (f"Adieu, adieu, to {say_adieu}")