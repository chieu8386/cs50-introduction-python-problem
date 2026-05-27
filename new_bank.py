def main():
    greet = input("Greet: ")
    result = value(greet)
    print (f"${result}")


def value(greeting):
    # Tận dụng return để khỏi elif va else va kết quả trả value dạng int cho đúng thực tế data
    greeting = greeting.lower().strip()
    if greeting.startswith("hello"):
        return 100
    if greeting.startswith("h"):
        return 20
    return 0


if __name__ == "__main__":
    main()

'''
## Đây là đoạn tự nghĩ va viết, trên là cách hay hơn va xử lý đúng phần trả value nên là int
def main():
    greet = input("Greet: ")
    greet= greet.lower().strip()
    check_greet = value(greet)
    print (check_greet)


def value(greet_value):
    
    if greet_value.startswith("hello"):
        return ("$0")
    elif greet_value.startswith("h"):
        return ("$20")
    else:
        return ("$100")


if __name__ == "__main__":
    main()
'''

   
