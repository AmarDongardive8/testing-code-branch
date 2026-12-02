
# Student class (can exist independently)
class Student:

    def __init__(self,name,age):
        self.__name = name
        self.__age = age


    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

# Department class (contains Students - Aggregation)
class Departments:

    def __init__(self,name):
        self.__dept_name = name
        self.__student_list = []

    def add_student(self,s:"Student"):
        self.__student_list.append(s)

    def get_student_list(self):
        return self.__student_list


    def show_student(self):
        print(f"\n student in {self.__dept_name} Department")
        for student in self.__student_list:
            print(f"\n Student name - {student.get_name()} an Age - {student.get_age()}")

d1 = Departments("Python")

s1 = Student("Amar",29)
s2 = Student("Ravi",30)

d1.add_student(s1)

d1.add_student(s2)
d1.show_student()


d2 = Departments("Machine Learning")
s3 = Student("Abhi",29)
s4 = Student("Prakhar",30)

d2.add_student(s3)
d2.add_student(s4)
d2.show_student()




# print(d1.get_student_list())



# IMPORTANT: Even if we delete the department, students still exist!
del d1  # Department deleted

# Students are still alive and can be used
print(f"\nStudent still exists: {s1.get_name()}")
# Output: Student still exists: Rahul

