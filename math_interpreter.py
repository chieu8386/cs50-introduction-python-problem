def main():
    phep_tinh = input("Nhap phep tinh: ")
    x,y,z = phep_tinh.split(" ")
    x = int(x)
    z = int(z)
    
    if y == "+":
        result = x + z
    elif y == "-":
        result = x - z
    elif y == "*":
        result = x * z
    elif y == "/":
        result = x / z
    print(f"{result:.1f}")
    
main()