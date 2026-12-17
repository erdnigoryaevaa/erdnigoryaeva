from abc import ABC, abstractmethod
from math import isfinite

class Person(ABC):
    """Общие данные человека и среднемесячные расходы."""
    def __init__(self, full_name, age, gender, expenses):
        self.full_name = full_name
        self.age = age
        self.gender = gender
        self.expenses = expenses

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError('ФИО не должно быть пустым')
        self.__full_name = value.strip()

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if type(value) is not int or not 0 <= value <= 120:
            raise ValueError('Возраст: целое число от 0 до 120')
        self.__age = value

    @property
    def gender(self):
        return self.__gender

    @gender.setter
    def gender(self, value):
        if value not in ('м', 'ж'):
            raise ValueError('Пол: м или ж')
        self.__gender = value

    @staticmethod
    def validate_money(value):
        """Проверка денежных сумм."""
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or value < 0:
            raise ValueError('Сумма должна быть конечной и неотрицательной')
        return float(value)

    @property
    def expenses(self):
        return self.__expenses

    @expenses.setter
    def expenses(self, value):
        self.__expenses = self.validate_money(value)

    @abstractmethod
    def average_income(self):
        """Среднемесячный доход в рублях."""

    def average_expense(self):
        return self.expenses

    def __str__(self):
        return f'{self.full_name}, возраст: {self.age}, пол: {self.gender}'
