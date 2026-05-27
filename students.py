'''Tạo class Student với:
- __init__: name, gpa (thang 0.0 đến 4.0)
- __str__  : in ra "name with GPA of x.x"
- property : validate name không rỗng
              validate gpa trong khoảng 0.0-4.0
'''

class Students:
    def __init__(self, name, gpa):
        if not name:
            raise ValueError ("Invalid Name")
        
        self.name = name
        self.gpa = gpa
    def __str__(self):
        return f"{self.name} gpa is {self.gpa}"
    
    @property
    def gpa(self):
        return self._gpa
    @gpa.setter
    def gpa(self, gpa):
        #if not (0.0 <= gpa <= 4.0):
        if gpa not in range (0, 4):
            raise ValueError ("Invalid gpa")
        self._gpa = gpa
        
def main():
    student = get_student()
    print(student)

def get_student():
    name = input("Name: ")
    gpa = float(input("GPA: "))
    return Students(name, gpa)
    

if __name__ == "__main__":
    main()
    