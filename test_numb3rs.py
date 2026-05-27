from numb3rs import validate

def test_format():
    assert validate ("127.0.0.1") == True
    assert validate ("127.0.0")  == False
    assert validate ("127.0.256.0") == False
    
def test_range():
    assert validate ("127.0.0.0.1") == False
    assert validate ("255.255.255.255") == True
    assert validate ("222.0") == False
    assert validate ("1") == False
    assert validate ("256.222.254.257") == False

def test_string():
    assert validate ("cat.255.222.0") == False
    assert validate ("222.254.0.1.dog") == False
    