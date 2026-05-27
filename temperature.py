'''
BÀI 2 — Class Temperature (ôn @classmethod, chuyển đổi đơn vị)
Yêu cầu:
- __init__      : celsius
- __str__       : "x°C"
- @classmethod  : from_fahrenheit(cls, f) → tạo từ °F
- @classmethod  : from_kelvin(cls, k)     → tạo từ K
- @property     : celsius không dưới -273.15 (absolute zero)
- method        : to_fahrenheit() → trả về °F
                  to_kelvin()     → trả về K
Công thức:
°F → °C : (f - 32) × 5/9
K  → °C : k - 273.15
°C → °F : (c × 9/5) + 32
°C → K  : c + 273.15
Chạy thử:
t = Temperature.from_fahrenheit(32)
print(t)              → "0.0°C"
print(t.to_kelvin())  → 273.15

t2 = Temperature(-300)  → ValueError (below absolute zero)
'''
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
            
    def __str__(self):
        return f"{self.celsius}°C"
    
    @classmethod
    def from_fahrenheit(cls, f):
        celsius = (float(f) - 32) * 5/9
        return cls(celsius)
    
    @classmethod
    def from_kelvin(cls, k):
        celsius = float(k) - 273.15
        return cls(celsius)
    
    def to_fahrenheit(self):
        return (self.celsius * 9/5) + 32
    
    def to_kelvin(self):
        return self.celsius + 273.15
    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, celsius):
        if float(celsius) < -273.15:
            raise ValueError ("Below absolute zero")
        self._celsius = float(celsius)
            
def main():
    t = Temperature.from_fahrenheit(32)
    print(t)
    print(t.to_kelvin())
    
    t2 = Temperature.from_kelvin(373.15)
    print(t2)
    print(t2.to_fahrenheit())
    
main()
