class Teacher:
    def __init__(self,name):
        self.__name = name

    def get_name(self):
        return self.__name

    def teach(self,s:"Student"):
        print(f"{self.__name} is teaching to {s.get_name()}")


class Student:
    def __init__(self,name):
        self.__name = name

    def get_name(self):
        return self.__name


t = Teacher("Ladhe Sir")

s = Student("Amar")

t.teach(s)

