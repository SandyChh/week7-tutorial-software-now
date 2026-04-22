class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        self.age = None
        self.marks = None

    def display(self):
        print("Name:", self.name)
        print("Roll:", self.roll)
        print("Age:", self.age)
        print("Marks:", self.marks)

    def setAge(self, age):
        self.age = age

    def setMarks(self, marks):
        self.marks = marks
    
    
def main():
    s = Student("Sandeep", 101)
    s.setAge(21)
    s.setMarks(88)
    s.display()

if __name__ == '__main__':
    main()