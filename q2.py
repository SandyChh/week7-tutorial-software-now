class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

def main():
    rect = Rectangle(5, 3)
    print("Area:", rect.area())

if __name__ == '__main__':
    main()