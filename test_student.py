import unittest
from student import Student
from course import Course


class TestStudent(unittest.TestCase):
    """Student sinifi icin birim testleri."""

    def setUp(self):
        # Her testten once yeni nesneler olusturulur
        self.student = Student(1001, "Ali", "Yilmaz", "Yapay Zeka Muhendisligi")
        self.course1 = Course("AII409", "Object-Oriented Programming II", 4)
        self.course2 = Course("AII419", "Image Processing", 3)

    # TC1: Constructor
    def test_student_creation(self):
        self.assertEqual(self.student.student_id, 1001)
        self.assertEqual(self.student.name, "Ali")
        self.assertEqual(self.student.surname, "Yilmaz")
        self.assertEqual(self.student.department, "Yapay Zeka Muhendisligi")
        self.assertEqual(self.student.gpa, 0.0)
        self.assertEqual(self.student.courses, [])

    # TC2: get_full_name
    def test_get_full_name(self):
        self.assertEqual(self.student.get_full_name(), "Ali Yilmaz")

    # TC3: enroll_course
    def test_enroll_course(self):
        self.student.enroll_course(self.course1)
        self.assertEqual(len(self.student.courses), 1)
        self.assertIn(self.course1, self.student.courses)

    # TC4: ayni derse iki kez kayit olunamaz
    def test_enroll_same_course_twice(self):
        self.student.enroll_course(self.course1)
        self.student.enroll_course(self.course1)
        self.assertEqual(len(self.student.courses), 1)

    # TC5: birden fazla ders
    def test_enroll_multiple_courses(self):
        self.student.enroll_course(self.course1)
        self.student.enroll_course(self.course2)
        self.assertEqual(len(self.student.courses), 2)

    # TC6: drop_course
    def test_drop_course(self):
        self.student.enroll_course(self.course1)
        self.student.drop_course(self.course1)
        self.assertNotIn(self.course1, self.student.courses)
        self.assertEqual(len(self.student.courses), 0)

    # TC7: alinmamis dersi birakma hata vermemeli
    def test_drop_course_not_enrolled(self):
        self.student.drop_course(self.course1)
        self.assertEqual(len(self.student.courses), 0)

    # TC8: GPA atama
    def test_set_gpa(self):
        self.student.gpa = 3.25
        self.assertEqual(self.student.gpa, 3.25)

    # TC9: __str__ ciktisi
    def test_str(self):
        text = str(self.student)
        self.assertIn("1001", text)
        self.assertIn("Ali Yilmaz", text)


if __name__ == "__main__":
    unittest.main()
