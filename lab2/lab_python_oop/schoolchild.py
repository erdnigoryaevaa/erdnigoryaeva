from .person import Person

class Schoolchild(Person):
    """Карманные деньги: среднемесячная сумма в рублях."""
    def __init__(self, full_name, age, gender, expenses, allowance):
        super().__init__(full_name, age, gender, expenses)
        self.allowance = allowance

    @property
    def allowance(self):
        return self.__allowance

    @allowance.setter
    def allowance(self, value):
        self.__allowance = self.validate_money(value)

    def average_income(self):
        return self.allowance

    def __str__(self):
        return super().__str__() + f', Карманные деньги: {self.allowance:.2f} руб.'
