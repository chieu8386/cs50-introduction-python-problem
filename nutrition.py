def main():
    while True:
        item = input ("Enter the fruit: ").strip().lower()
        result = get_calories(item)
        if result != None:
            print(f"Calories: {result}")
            break
        else:
            print ("Không có")

def get_calories(item):
    calories_dict = {"apple": 130, "avocado": 50, "banana": 110, "orange": 200, "lemon": 90, "grapes": 80}
    return calories_dict.get(item)
    
main()