class ShadowingTest:
    def __init__(self):
        self.x = 10
        self.y= 50
    def printInfo(self, x):
        print(f'區域變數:{x}')
        print(f'屬性x:{self.x}')
        print(f'屬性y:{self.y}')

s = ShadowingTest()
print(s.printInfo(40))