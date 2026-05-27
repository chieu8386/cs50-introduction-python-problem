def main():
    while True:
        fraction = input("Fraction: ")
        try:
            # Bước 1: Chuyển đổi chuỗi thành con số
            percentage = convert(fraction)
            # Bước 2: Hiển thị kết quả
            print(gauge(percentage))
            break # Thoát vòng lặp nếu thành công
        except (ValueError, ZeroDivisionError):
            pass

def convert(fraction):
    # Tách x và y từ tham số fraction được truyền vào
    x, y = fraction.split("/")
    x = int(x)
    y = int(y)
    
    if y == 0:
        raise ZeroDivisionError
    if x > y:
        raise ValueError
    
    # TẠO BUG: Trả về chuỗi (str) thay vì số nguyên (int)
    return str(round(x / y * 100))

def gauge(percent):
    # Chú ý: Vì convert đang trả về str, hàm gauge này có thể bị lỗi 
    # khi so sánh percent <= 1. Đây chính là cái bẫy để pytest bắt được!
    if percent <= 1:
        return "E"
    elif percent >= 99:
        return "F"
    else:
        return f"{percent}%"

if __name__ == "__main__":
    main()