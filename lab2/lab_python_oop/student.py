from .person import Person

class Student(Person):
    """Стипендия: среднемесячная сумма в рублях."""
    def __init__(self, full_name, age, gender, expenses, scholarship, part_time_income=0):
        super().__init__(full_name, age, gender, expenses)
        self.scholarship = scholarship
        self.part_time_income = part_time_income

    @property
    def scholarship(self):
        return self.__scholarship

    @scholarship.setter
    def scholarship(self, value):
        self.__scholarship = self.validate_money(value)

    @property
    def part_time_income(self):
        return self.__part_time_income

    @part_time_income.setter
    def part_time_income(self, value):
        self.__part_time_income = self.validate_money(value)

    def average_income(self):
        return self.scholarship + self.part_time_income

    def __str__(self):
        return super().__str__() + f', Стипендия: {self.scholarship:.2f} руб.' + f', подработка: {self.part_time_income:.2f} руб.'
