class MyClass():
    def __init__(self):
        self.text = 'ABC'
    def clear(self):
        self.text = ''

A = MyClass()
print(A.text)
A.clear()
print(A.text)