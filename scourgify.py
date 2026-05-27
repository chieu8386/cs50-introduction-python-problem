import sys, csv

def main():
    
    if len(sys.argv) < 3:
        sys.exit ("Too few command-line arguments")
    
    elif len(sys.argv) > 3:
        sys.exit ("Too many command-line arguments")
    
    if not sys.argv[1].endswith(".csv"):
        sys.exit ("Not a CSV file")
    students = []
    try:
        
        with open (sys.argv[1], "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append(row)
    except FileNotFoundError:
        sys.exit (f"Could not read {sys.argv[1]}")
    
    with open (sys.argv[2], "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=['first', 'last', 'house'])
        writer.writeheader()
        
        for student in students:
            last, first = student['name'].split(", ") #chỗ này split(", ") có thêm spacebar sau "," để xử lý sạch đẹp do tên sinh viên "Tan, Chieu" có space o giua "," va CHIEU
        
            writer.writerow({
                "first": first.strip(),
                "last": last.strip(),
                "house": student['house']
            })
        
    
if __name__ == "__main__":
    main()
    