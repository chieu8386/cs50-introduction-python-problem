## FACE ICON
def convert(s):
    s = s.replace(":)", "🙂")
    s = s.replace(":(", "🙁")
    return s 

def main():
    user_inp = input("Nhap chuoi ky tu")
    print(convert(user_inp))
    
main()