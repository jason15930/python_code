class Student():
    def __init__(self):
        self.sno = ''
        self.sname=''
    def iam(self):
        print(f'I am {self.sno}:{self.sname}')

s1 = Student()
s1.sno = '1001'
s1.sname = 'John'
s1.iam()

s1 = Student()
s1.sno = '1002'
s1.sname = 'Mary'
s1.iam()