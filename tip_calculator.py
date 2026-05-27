def main():
    dollars = dollar_to_float(input("How much was meal cost?"))
    percent = percent_to_float(input("What percentage would you like to tip?"))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

def dollar_to_float(d):
    #d = d.replace("$", "")
    return float(d.replace("$", ""))

def percent_to_float(p):
    #p = p.replace("%", "")
    return float(p.replace("%", ""))/100

main()