class person:
    def __init__(self,name):
       self.name=name 
#Employee inherits from person
class Employee(person):
    def show_role(self):
        print(self.name,"is an employee")
emp=Employee("mintu")
print("Name:", emp.name)
emp.show_role()