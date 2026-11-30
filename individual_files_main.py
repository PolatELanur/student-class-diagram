from student import Student
from course import Course


def main():
    s = Student(20222048, "Elanur", "Polat", "Computer Engineering")
    s.gpa = 3.25

    c1 = Course("AII409", "Object-Oriented Programming II", 4)
    c2 = Course("AII419", "Image Processing", 3)

    s.enroll_course(c1)
    s.enroll_course(c2)

    print(s)
    s.list_courses()

    s.drop_course(c2)
    print("--- After dropping course ---")
    s.list_courses()


if __name__ == "__main__":
    main()
