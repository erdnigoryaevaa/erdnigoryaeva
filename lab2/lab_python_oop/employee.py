from .person import Person

class Employee(Person):
    """Зарплата: среднемесячная сумма в рублях."""
    def __init__(self, full_name, age, gender, expenses, salary, commute_cost=0):
        super().__init__(full_name, age, gender, expenses)
        self.salary = salary
        self.commute_cost = commute_cost

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        self.__salary = self.validate_money(value)

    def average_income(self):
        return self.salary

    @property
    def commute_cost(self):
        return self.__commute_cost

    @commute_cost.setter
    def commute_cost(self, value):
        self.__commute_cost = self.validate_money(value)

    def average_expense(self):
        return super().average_expense() + self.commute_cost

    def __str__(self):
        return super().__str__() + f', Зарплата: {self.salary:.2f} руб.' + f', проезд: {self.commute_cost:.2f} руб.'
