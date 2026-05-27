raw_greet = input("Nhap cau chao: ")
new_greet = ""

for char in raw_greet:
    if char.lower() not in ["a","e","i","o","u"]:
        new_greet += char
   
print(new_greet)        
