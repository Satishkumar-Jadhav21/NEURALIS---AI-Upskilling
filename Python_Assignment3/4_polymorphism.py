class Student:

    def display_info(self):
        print("Student Information")


class HighSchoolStudent(Student):

    def display_info(self):
        print("High School Student Information")


def print_student_info(student):
    student.display_info()


student1 = Student()
student2 = HighSchoolStudent()

print_student_info(student1)
print_student_info(student2)