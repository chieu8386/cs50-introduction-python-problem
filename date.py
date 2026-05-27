months = {
    'January': 1,
    'February': 2,
    'March': 3,
    'April': 4,
    'May': 5,
    'June': 6,
    'July': 7,
    'August': 8,
    'September': 9,
    'October': 10,
    'November': 11,
    'December': 12,
}

def main():
    while True:
        date = input("Date: ").strip()
        try:
            m, d, y = get_date(date)
            print (f"{y}-{m:02d}-{d:02d}")
            break
        except ValueError:
            pass

def get_date(date):
    if "/" in date:
        m, d, y = date.split("/")
        m, d, y = int(m), int(d), int(y)
    elif "," in date:
        parts = date.split()
        if parts[0] not in months:
            raise ValueError
        m = months[parts[0]]
        d = int(parts[1].replace(",",""))
        y = int(parts[2])
    else:
        raise ValueError
    
    if not (1 <= m <= 12 and 1 <= d <= 31 and y > 0):
        raise ValueError
    
    return m, d, y

main()
