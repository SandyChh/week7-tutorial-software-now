class StringHandler:
    def __init__(self):
        self.text = ""

    def get_String(self):
        self.text = input("Enter a string: ")

    def print_String(self):
        print(self.text.upper())

def main():
    obj = StringHandler()
    obj.get_String()
    obj.print_String()

if __name__ == '__main__':
    main()