from new_bank import value
import pytest

def test_value_lower():
    
    assert value("hello") == 0
    assert value("what's up") == 100
    assert value("hi") == 20

def test_value_upper():

    assert value("HELLO") == 0
    assert value("Hi") == 20

def test_value_long_str():
    
    assert value("hi there!") == 20
    assert value(" hello there!") == 0
