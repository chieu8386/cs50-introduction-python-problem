def main():
    # Bước 1: Lấy dữ liệu từ người dùng ở đây
    raw_str = input("Greet: ")
    
    # Bước 2: Truyền dữ liệu đó vào hàm để xử lý
    new_str = shorten(raw_str)
    
    # Bước 3: In kết quả trả về
    print(new_str)


def shorten(word):
    # Khởi tạo chuỗi rỗng để chứa kết quả
    result = ""
    
    # Duyệt qua từng ký tự trong biến 'word' được truyền vào
    for char in word:
        if char not in ["a", "e", "i", "o", "u"]:
            result += char
            
    # QUAN TRỌNG: Trả kết quả về cho nơi gọi nó
    return result


if __name__ == "__main__":
    main()


'''
# Cách viết khác, tuy nhiên cần hiểu rõ ở đây là "new_str" ở def main() và def shorten() là hai biến khác nhau dù trùng tên, vì nó là local variable.
def main():
    raw_str = input("Greet: ")
    # Hứng kết quả vào túi tên new_str
    new_str = shorten(raw_str) 
    print(new_str)

def shorten(word):
    # Tạo túi rỗng tên new_str (túi này chỉ nằm trong hàm này thôi)
    new_str = "" 
    for char in word:
        if char.lower() not in ["a", "e", "i", "o", "u"]:
            new_str += char
    
    # Ném giá trị trong túi ra ngoài
    return new_str
'''