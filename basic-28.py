file = open('data.txt')
data = file.read()
print(data)
file.close()

with open("data.txt") as file2:
    data2 = file2.read()
    print(data2)

try:
    with open("data2.txt") as file3:
        data3 = file3.read()
        print(data3)
except:
    print("no such file")