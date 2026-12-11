from datetime import date

class Employee:
    def __init__(self,name,salary,birthyear):
        self.name=name
        self.salary=salary
        self.birthyear=birthyear
        
    def bonous(self):
        return self.salary*0.20
    
    def empage(self):
        return (date.today().year)-self.birthyear
        
emp1=Employee("Prajwal",80000,2001)
print(emp1.name)
print(emp1.empage())
        