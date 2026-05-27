def main():
    plate = input ("Plate: ")
    if is_valid(plate):
        print ("Valid")
    else:
        print ("Invalid")
        
def is_valid(s):
    # Kiểm tra độ dài plate
    if len(s) < 2 or len(s) > 6:
        return False
    # Kiểm tra 2 ký tự đầu phải là chữ
    if not s[0].isalpha() or not s[1].isalpha():
        return False
    # Kiểm tra ký tự đặc biệt
    for char in s:
        if not char.isalpha() and not char.isdigit():
            return False
    # number phải ở cuối
    found_digit = False
    for char in s:
        if char.isdigit():
            found_digit = True
        if found_digit and char.isalpha():
           return False
    
    return True

if __name__ == "__main__":
    main()