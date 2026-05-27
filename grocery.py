counts = {}                          # dict lưu item → số lượng

while True:
    try:
        item = input().strip().upper() # chuyển thành chữ hoa
        if item in counts:
            counts[item] += 1      # đã có → cộng thêm 1
        else:
            counts[item] = 1       # chưa có → khởi tạo = 1
    except EOFError:
        break                          # thoát vòng lặp

for item in sorted(counts):             # sắp xếp theo alphabet
    print(f"{counts[item]} {item}")  # in số lượng + tên item