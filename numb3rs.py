import re
import sys

def main():
    print (validate(input("Enter IP Address: ")))
    
def validate(ip):
    matches = re.search(r"^([0-9]+)\.([0-9]+)\.([0-9]+)\.([0-9]+)$", ip)
    if matches:
        for i in range (1, 5):
            if int(matches.group(i)) > 255 or int(matches.group(1)) == 0:
                return False
        return True
    else:
        return False

if __name__ == "__main__":
    main()
    
