def main():
    file_name = input ("Enter your file name: ")
    file_name = file_name.lower().strip()
    if file_name.endswith(".gif"):
        print ("image/gif")
    elif file_name.endswith ((".jpeg", ".jpg")): # Dùng tuple để kết hợp endswith hoặc dùng OR elif file_name.endswith(".jpeg") or file_name.endswith(".jpg"):
    # Nếu viết dạng list [] thì không ra đúng kết quả, code chỉ trả về kết quả ở ELSE vì ENDSWITH chỉ dùng với TUPLE
    # ở câu ELIF đang viết dùng 2 lần () là do vừa () của endswith() và của tuple()    
        print ("image/jpeg")
    elif file_name.endswith(".png"):
        print ("image/png")
    elif file_name.endswith(".pdf"):
        print ("application/pdf")
    elif file_name.endswith(".zip"):
        print ("application/zip")
    elif file_name.endswith(".txt"):
        print ("text/plain")
    else:
        print ("application/octet-stream")

main()