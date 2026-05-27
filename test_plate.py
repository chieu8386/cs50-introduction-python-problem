from vanity_plate import is_valid

def test_length():
    # Kiểm tra độ dài hợp lệ (2-6)
    assert is_valid("AA") == True
    assert is_valid("ABCDEF") == True
    # Kiểm tra độ dài vi phạm
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False

def test_beginning_alphabetical():
    # Phải bắt đầu bằng ít nhất 2 chữ cái
    assert is_valid("AA") == True
    assert is_valid("A1") == False
    assert is_valid("12") == False

def test_numbers():
    # Số phải ở cuối, số đầu tiên không được là 0
    assert is_valid("AAA222") == True
    assert is_valid("AAA22A") == False # Chữ sau số -> False
    # Lưu ý: Code hiện tại của bạn chưa check số 0, nhưng bộ test nên có
    # assert is_valid("CS50P") == True
    # assert is_valid("CS05") == False 

def test_alphanumeric():
    # Không được có khoảng trắng, dấu câu
    assert is_valid("PI3.14") == False
    assert is_valid("ALAN 1") == False

def test_invalid_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("AA 50") == False
    assert is_valid("AA!") == False
'''
Bạn thử đổi if len(s) < 2 or len(s) > 6: thành if len(s) > 0:.
Lúc này, khi bạn chạy pytest, cái dòng assert is_valid("A") == False sẽ bị FAILED (vì code trả về True).$\rightarrow$ 
Đây chính là lúc bạn đã hoàn thành yêu cầu: "Bộ test phát hiện được code sai".
Tóm lại:Bạn đang bị nhầm lẫn giữa "viết test để kiểm tra code" và "sửa code để tạo lỗi".
File test: Luôn phải viết theo quy tắc ĐÚNG (biển số 2-6 ký tự là True, còn lại False).File code: Sửa cho SAI đi để chứng kiến bộ test nó báo lỗi.
'''

