class Person:
    def __init__(self, name):
        self.name=name
class job:
    def __init__(self, salary):
        self.salary=salary
class Employee(Person, job): 
    def __init__(self, name, salary):
        Person.__init__(self, name)
        job.__init__(self, salary)
    def details(self):
        print(self.name, "earns, self.salary")
emp=Employee("mintu",50000)
emp.details()