class Emp:
    def __init__(self):
        self.salary = 0
    def set_salary(self, salary):
        if(salary>40000):
            self.salary = 40000
        else:
            self.salary = salary
    def showSal(self):
        print(f'salary = {self.salary}')

class Manager(Emp):
    def __init__(self):
        super().__init__()
        self.bonus = 0
    def set_salary(self, salary):
        if (salary>60000):
            self.salary = 60000
        else:
            self.salary = salary
    def showSal(self):
        print(f'salary = {self.salary + self.bonus}')

