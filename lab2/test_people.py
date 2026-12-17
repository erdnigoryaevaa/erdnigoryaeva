import unittest
from lab_python_oop import Person, Schoolchild, Student, Employee

class TestPeople(unittest.TestCase):
    def setUp(self):
        self.school = Schoolchild('Иванов Иван', 15, 'м', 1500, 2000)
        self.student = Student('Петрова Анна', 19, 'ж', 10000, 4000, 12000)
        self.employee = Employee('Сидоров Олег', 35, 'м', 35000, 70000, 3000)

    def test_school(self):
        self.assertEqual(self.school.average_income(), 2000)
        self.assertEqual(self.school.average_expense(), 1500)

    def test_student(self):
        self.assertEqual(self.student.average_income(), 16000)
        self.assertEqual(self.student.average_expense(), 10000)

    def test_employee(self):
        self.assertEqual(self.employee.average_income(), 70000)
        self.assertEqual(self.employee.average_expense(), 38000)

    def test_age(self):
        with self.assertRaises(ValueError):
            self.school.age = -1

    def test_money(self):
        with self.assertRaises(ValueError):
            self.student.scholarship = -1

    def test_gender(self):
        with self.assertRaises(ValueError):
            self.school.gender = ''

    def test_name(self):
        with self.assertRaises(ValueError):
            self.school.full_name = ' '

    def test_inheritance(self):
        self.assertIsInstance(self.student, Person)
        self.assertIs(Student.average_expense, Person.average_expense)
        self.assertIsNot(Employee.average_expense, Person.average_expense)

    def test_abstract(self):
        with self.assertRaises(TypeError):
            Person('Иван', 20, 'м', 100)

    def test_setter(self):
        self.employee.salary = 80000
        self.assertEqual(self.employee.average_income(), 80000)

if __name__ == '__main__':
    unittest.main()
