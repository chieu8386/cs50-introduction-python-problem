import os, sys
from PIL import Image, ImageOps

def main():
    # Check dieu kien so luong truoc khi check dieu kien ext khac nhau, neu hoan doi se bi loi Index Error
    if len(sys.argv) < 3:
        sys.exit ("Too few command-line argument")
    
    if len(sys.argv) > 3:
        sys.exit ("Too many command-line arguments")
        
    ext1 = os.path.splitext(sys.argv[1])[1].lower()
    ext2 = os.path.splitext(sys.argv[2])[1].lower()
    valid_ext = ['.jpeg', '.jpg', '.png']
    
    if ext1 != ext2:
        sys.exit ("Input and output have different extensions")
    if ext2 not in valid_ext:
        sys.exit ("Invalid output")
    convert_image()
    
def convert_image():
    try:
        # Mở file áo somi lấy size
        shirt = Image.open("shirt.png")
        size = shirt.size
        
        # Mở file mặt người để xử lý trước khi ghép ảnh
        with Image.open(sys.argv[1]) as muppet_image:
            muppet_fit = ImageOps.fit(muppet_image, size)
            
            # Ghép ảnh
            muppet_fit.paste (shirt, shirt)
            
            # Lưu ảnh
            muppet_fit.save(sys.argv[2])
    except FileNotFoundError:
        sys.exit ("Input file does not exist")

if __name__ == "__main__":
    main()