def cal(start, end):
    add = 0
    mul = 1
    for i in range(start, end+1):
        add += i
        mul *= i
    return add, mul

start = int(input('起始值:'))
end = int(input('終止值:'))
add, mul = cal(start, end)
print('累加和為:{}，乘積值為:{}'.format(add, mul))

print('-'*100)
print('第二題: ')

def F2C(C):
    return C*1.8+32

tempc = float(input('請輸入攝氏溫度:'))
print(f'華氏溫度為: {F2C(tempc):.1f}度')