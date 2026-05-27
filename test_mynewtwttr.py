from new_mytwttr import shorten 
import pytest

def test_str():
    assert shorten("Hello") == "Hll"
    assert shorten("HELLO") == "HLL"
    assert shorten("Hello, world!") == "Hll, wrld!"
    assert shorten(".,!?") == ".,!?"
    assert shorten("12345") == "12345"
    
def test_error():
    with pytest.raises(TypeError):
        shorten (1234)

