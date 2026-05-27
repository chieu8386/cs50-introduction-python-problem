def main():
    time = input("Nhap khung gio: ")
    time = convert(time)
    
    if 7.0 <= time <= 8.0:
        print("Breakfast time")
    elif 12.00 <= time <= 13.00:
        print("Lunch time")
    elif 18.00 <= time <= 19.00:
        print ("Dinner time")
def convert(time):
    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes)
    return hours+minutes/60

main()