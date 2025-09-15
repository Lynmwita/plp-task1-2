# Base class
class Person:
    def __init__(self, name, age):
        self._name = name       # protected attribute (convention: one underscore)
        self.__age = age        # private attribute (double underscore)

    def get_age(self):
        """Public method to safely access private attribute"""
        return self.__age

    def greet(self):
        """Method that can be overridden"""
        return f"Hello, my name is {self._name}."


# Child class 1
class Student(Person):
    def __init__(self, name, age, major):
        super().__init__(name, age)
        self.major = major

    def greet(self):
        # Polymorphism: override greet
        return f"Hi, I'm {self._name}, a {self.major} student, and I'm {self.get_age()} years old."


# Child class 2
class Employee(Person):
    def __init__(self, name, age, job_title):
        super().__init__(name, age)
        self.job_title = job_title

    def greet(self):
        return f"Good day, I'm {self._name}, working as a {self.job_title}, age {self.get_age()}."


# Example usage
p1 = Person("Naz", 30)
p2 = Student("Ham", 20, "Computer Science")
p3 = Employee("Charlie", 40, "Software Engineer")

print(p1.greet())        # From base class
print(p2.greet())        # Overridden in Student
print(p3.greet())        # Overridden in Employee

print(f"Alice's age (via getter): {p1.get_age()}")