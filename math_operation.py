# 宣告
# input 0 output 0
def test():
    print("............xxxx") 

# input 1 output 1
def f1(x):
    return (x**2+x+1)
# input 2 output 1
def f2(x,y):
    return (x**2+y**2+1)
# input 2 output 1
def f3(begin, end):
    total = 0
    for i in range(begin, end+1):
        total+=i # total=total+i
    return total
# input 2 output 4
def operation1(x,y):
    mul = x*y
    add = x+y
    minus = x-y
    div = x/y
    return [mul, add ,minus, div]

# input 2 output 4
def operation2(x,y):
    mul = x*y
    add = x+y
    minus = x-y
    div = x/y
    return mul, add ,minus, div