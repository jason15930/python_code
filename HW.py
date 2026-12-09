print('第一題: ')

top_length = int(input('請輸入上底長度: '))
bottom_length = int(input('請輸入下底長度: '))
higth = int(input('請輸入高度: '))
print(f'梯形面積為: {(top_length+bottom_length)*higth/2.0}')

print('-'*100)
print('第二題: ')

ur_height = float(input('請輸入身高(cm): '))
ur_weight = float(input('請輸入體重(kg): '))
ur_BMI = ur_weight/((ur_height/100)**2)
if ur_BMI >= 35:
    msg = '重度肥胖'
elif ur_BMI >= 30:
    msg = '中度肥胖'
elif ur_BMI >= 27:
    msg = '輕度肥胖'
elif ur_BMI >= 24:
    msg = '稍重'
elif ur_BMI >= 18.6:
    msg = '正常範圍'
else:
    msg = '體重過輕'
print(f'BMI 值為{ur_BMI:.2f}，屬{msg}')

print('-'*100)
print('第三題: ')

choose = int(input('要轉換(1)公尺 -> 英呎 (2)公斤 -> 英磅: '))
if choose == 1:
    num = float(input('請輸入欲轉換的數字: '))
    print(f'{num:.6f}公尺={num*3.28:.6f}英呎')
elif choose == 2:
    num = float(input('請輸入欲轉換的數字: '))
    print(f'{num:.6f}公斤={num*2.2:.6f}英磅')
else:
    print('無此選項')