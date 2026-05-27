camelcase = input ("Nhập tên biến: ")
snake_case = ""

for char in camelcase:
    if char.isupper():
        snake_case += '_' + char.lower()
    else:
        snake_case += '_' + char 
        
print (snake_case)