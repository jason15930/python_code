class Animal():
    def __init__(self, name):
        self.name = name
    def fly(self):
        print(f'{self.name} fly!')

class Bird(Animal):
    def mymethod(self):
        print("Hello World")

p = Bird("parrot")
p.fly()
p.mymethod()