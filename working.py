import re
import sys

def main():
    print(convert(input("Hours: ")))
    
def convert(s):
    
    pattern = r"^(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s+to\s+(\d{1,2})(?::(\d{2}))?\s+(AM|PM)$"
     
    if matches := re.search (pattern, s):
        groups = matches.groups()
        results = []
        
        for i in range (0,6,3):
            h = int(groups[i])
            m = int(groups[i+1]) if groups[i+1] else 0
            period = groups[i+2]
            if h > 12 or m >= 60:
                raise ValueError
            if period == "PM" and h != 12:
                h += 12
            elif period == "AM" and h == 12:
                h = 0
            results.append(f"{h:02}:{m:02}")
        return f"{results[0]} to {results[1]}"
    raise ValueError
                

            
if __name__ == "__main__":
    main()
    
'''
import re

def convert(s):
    # Regex giải thích:
    # (12|1[0-2]|[1-9]) : Giờ từ 1-12
    # (?::([0-5][0-9]))? : Nhóm phút (có dấu : và 2 chữ số từ 00-59), dấu ? ngoài cùng là có hoặc không
    # \s+(AM|PM) : Khoảng trắng và AM/PM
    # \s+to\s+ : Chữ "to" nằm giữa
    
    pattern = r"^(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s+to\s+(\d{1,2})(?::(\d{2}))?\s+(AM|PM)$"
    
    if matches := re.search(pattern, s):
        # Bóc tách dữ liệu
        h1, m1, p1, h2, m2, p2 = matches.groups()
        
        # Chuyển đổi và kiểm tra logic cho từng mốc thời gian
        time1 = format_24h(h1, m1, p1)
        time2 = format_24h(h2, m2, p2)
        
        return f"{time1} to {time2}"
    
    # Nếu không khớp Regex, CS50 yêu cầu raise ValueError
    raise ValueError

def format_24h(hour, minute, period):
    h = int(hour)
    m = int(minute) if minute else 0
    
    # Kiểm tra tính hợp lệ của giờ và phút
    if h > 12 or m >= 60:
        raise ValueError
        
    # Chuyển đổi sang 24h
    if period == "PM" and h != 12:
        h += 12
    elif period == "AM" and h == 12:
        h = 0
        
    return f"{h:02}:{m:02}"
'''
