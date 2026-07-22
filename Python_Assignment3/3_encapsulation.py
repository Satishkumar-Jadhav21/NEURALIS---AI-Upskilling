class Student:

    def __init__(self, name, age, grade):
        self.name = name
        self.__age = age
        self.grade = grade

    def set_age(self, age):
        self.__age = age

    def get_age(self):
        return self.__age


student = Student("Satish", 21, "A")

print(student.get_age())

student.set_age(22)

print(student.get_age())