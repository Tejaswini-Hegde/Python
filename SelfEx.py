# Example 3

class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def getGrade(self):
        return self.grade


class Course:
    def __init__(self, name, maxStudents):
        self.name = name
        self.maxStudents = maxStudents
        # We can create any no. of attributes inside the class and no need to pass
        self.students = []

    def addStudents(self, student):
        if (len(self.students)) < self.maxStudents:
            self.students.append(student)
            return True
        return False

    def getAverage(self):
        value = 0
        for student in self.students:
            value += student.getGrade()
            print("Grade added is :",student.getGrade())
        return value/len(self.students)


s1 = Student("Avi", 19, 89)
s2 = Student("Ani", 19, 67)
s3 = Student("Sony", 19, 74)

course = Course("Science", 3)
course.addStudents(s1)
course.addStudents(s2)
for student in course.students:
    print(student.name)
print("Average is :", course.getAverage())
print(course.students[0].name, course.students[1].name)
print(course.getAverage())
