class Student:

    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_info(self):
        print(self.name)
        print(self.age)
        print(self.grade)


class HighSchoolStudent(Student):

    def __init__(self, name, age, grade, grade_level):
        super().__init__(name, age, grade)
        self.grade_level = grade_level

    def display_info(self):
        super().display_info()
        print("Grade Level:", self.grade_level)


student = HighSchoolStudent("Rahul", 17, "A+", "12th")
student.display_info()