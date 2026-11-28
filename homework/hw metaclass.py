# 1
from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def calculate_bonus(self):
        pass

    def show_info(self):
        print(f"position: {self.__class__.__name__.lower()}")
        print(f"name: {self.name}")
        print(f"salary: {self.salary}")
        print(f"bonus: {self.calculate_bonus()}")
        print(self.work())


class Programmer(Employee):
    def work(self):
        return f"{self.name} writes code."

    def calculate_bonus(self):
        return self.salary * 0.15


class Designer(Employee):
    def work(self):
        return f"{self.name} creates designs."

    def calculate_bonus(self):
        return self.salary * 0.10


class Manager(Employee):
    def work(self):
        return f"{self.name} manages the team."

    def calculate_bonus(self):
        return self.salary * 0.20


employees = [
    Programmer("oleksandr", 50000),
    Designer("maria", 40000),
    Manager("iryna", 60000),
]

for employee in employees:
    employee.show_info()
    print()


# 2
from abc import ABC, ABCMeta


class ValidationMeta(ABCMeta):
    def __new__(mcls, name, bases, namespace, **kwargs):
        if any(isinstance(base, ValidationMeta) for base in bases):
            errors = []

            wrong_methods = [
                attr
                for attr, value in namespace.items()
                if callable(value)
                and not (attr.startswith("__") and attr.endswith("__"))
                and not attr.startswith("do_")
            ]
            if wrong_methods:
                errors.append("methods do not start with 'do_': " + ", ".join(wrong_methods))

            if "description" not in namespace:
                namespace["description"] = "no description"
            elif not isinstance(namespace["description"], str):
                errors.append("attribute description must be a string")

            if errors:
                raise ValueError(f"class {name.lower()} does not meet the requirements: " + "; ".join(errors))

        return super().__new__(mcls, name, bases, namespace, **kwargs)


class ValidatedClass(ABC, metaclass=ValidationMeta):
    pass


def make_good_class():
    class GoodClass(ValidatedClass):
        description = "class that performs tasks"

        def do_task(self):
            return "task done"

        def do_something_else(self):
            return "something else done"

    return GoodClass


def make_no_description_class():
    class NoDescriptionClass(ValidatedClass):
        def do_work(self):
            return "working"

    return NoDescriptionClass


def make_bad_methods_class():
    class BadMethodsClass(ValidatedClass):
        description = "class with wrong methods"

        def task(self):
            return "..."

    return BadMethodsClass


def make_bad_description_class():
    class BadDescriptionClass(ValidatedClass):
        description = 42

        def do_task(self):
            return "..."

    return BadDescriptionClass


for factory in [make_good_class, make_no_description_class, make_bad_methods_class, make_bad_description_class]:
    try:
        cls = factory()
        obj = cls()
        print(f"class {cls.__name__.lower()} created successfully. description: {obj.description}")
    except ValueError as error:
        print(f"error: {error}")