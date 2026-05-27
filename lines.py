import sys

def main():
    # 1. Kiểm tra số lượng đối số (sys.argv)
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    # 2. Kiểm tra định dạng file .py
    if not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    # 3. Mở file và đếm dòng
    try:
        with open(sys.argv[1], "r") as f:
            count_lines = 0
            for line in f:
                # Loại bỏ khoảng trắng thừa ở đầu dòng để kiểm tra chính xác
                clean_line = line.lstrip()
                
                # Bỏ qua nếu dòng trống hoặc bắt đầu bằng dấu #
                if not clean_line or clean_line.startswith("#"):
                    continue
                
                # Nếu không phải comment hay dòng trống thì đếm
                count_lines += 1
            
            print(count_lines)

    except FileNotFoundError:
        sys.exit("File does not exist")

if __name__ == "__main__":
    main()