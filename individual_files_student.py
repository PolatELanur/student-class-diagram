from course import Course


class Student:
    """Student class: Student entity in the class diagram.
    Relationship: Student 1..* -- * Course (association)."""

    def __init__(self, student_id: int, name: str, surname: str, department: str):
        # Attributes
        self.student_id = student_id
        self.name = name
        self.surname = surname
        self.department = department
        self.gpa = 0.0
        self.courses: list[Course] = []

    # Methods
    def enroll_course(self, course: Course) -> None:
        if course not in self.courses:
            self.courses.append(course)

    def drop_course(self, course: Course) -> None:
        if course in self.courses:
            self.courses.remove(course)

    def list_courses(self) -> None:
        print(f"{self.get_full_name()} - Enrolled courses:")
        for c in self.courses:
            print(f"  * {c}")

    def get_full_name(self) -> str:
        return f"{self.name} {self.surname}"

    def __str__(self) -> str:
        return (f"Student[id={self.student_id}, name={self.get_full_name()}, "
                f"department={self.department}, gpa={self.gpa}]")
