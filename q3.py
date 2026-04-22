class Person:
    def getGender(self):
        pass


class Male(Person):
    def getGender(self):
        print("Male")


class Female(Person):
    def getGender(self):
        print("Female")

def main():
    m = Male()
    f = Female()

    m.getGender()
    f.getGender()

if __name__ == '__main__':
    main()