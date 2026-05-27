amount_due = 50
total = 0
max_attemps = 5
attemps = 0
while total < amount_due:
    print (f"Amount Due: {amount_due - total}")
    try:
        coin = int(input("Nhap coin: "))
        if coin in [5,10,25]:
            total += coin
        else:
            print ("Coin khong hop le! Chi dung 5,10,25")
    except ValueError:
        attemps += 1
        remaining = max_attemps - attemps
        if remaining > 0:
            print(f"Sai rồi! Còn {remaining} lần thử.")
        else:
            print("Hết lượt thử. Chương trình thoát.")
            break    
          
print (f"Change Owe: {total - amount_due}")

## Đoạn code bên dưới cho trường hợp nhập sai số COIN hoac nhập chữamount_due = 50
total = 0
MAX = 5
attempts = 0

while total < amount_due:
    print(f"Amount Due: {amount_due - total}")
    
    try:
        coin = int(input("Nhap coin: "))
        valid_coin = coin in [5, 10, 25]
    except ValueError:
        valid_coin = False          # chữ/ký tự → cũng coi là không hợp lệ

    if valid_coin:
        total += coin
        attempts = 0               # reset đếm khi nhập đúng
    else:
        attempts += 1
        remaining = MAX - attempts
        if remaining > 0:
            print(f"Không hợp lệ! Chỉ dùng 5, 10, 25. Còn {remaining} lần thử.")
        else:
            print("Hết lượt thử. Chương trình thoát.")
            break

print(f"Change Owe: {total - amount_due}")