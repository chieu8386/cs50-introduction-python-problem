import pytest
from fuel import convert, gauge

def test_convert():
    # Kiểm tra xem convert có trả về đúng số nguyên không
    assert convert("3/4") == 75
    assert convert("1/4") == 25
    assert convert("0/100") == 0
    assert convert("1/100") == 1

def test_gauge():
    # Kiểm tra việc hiển thị các nhãn E, F và %
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(50) == "50%"

def test_errors():
    # Kiểm tra xem convert có quăng lỗi đúng lúc không
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
    with pytest.raises(ValueError):
        convert("5/4")
    with pytest.raises(ValueError):
        convert("three/four")