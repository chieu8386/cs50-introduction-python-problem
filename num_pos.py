# bài tập tìm số lớn nhất và in ra kết quả vị trí của số lớn nhất chứ không phải là hiển thị kết quả số lớn nhất
# thuật toán Tìm kiếm Tuyến tính (Linear Search). Trong Big Tech, chúng mình gọi đây là phương pháp "quét cạn" (Brute Force).
# Đang là viết dạng Brute Force
nums = [4,2,7,3,8,1]
pos = -1
for i in range (len(nums)):
    if nums[i] == 8:
        pos = i
        break
print(pos)

# Viết cách Pythonic sử dụng hàm index()

if 8 in nums:
    pos = nums.index(8)
else:
    pos = -1

# Data Science viết dùng hàm enumerate() để lấy value và chỉ mục (index)
 for i, v in enumerate(nums):
     if v == 8:
         pos = i
        break 
    
    
    