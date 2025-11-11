str1 = input()
num1 = float(str1.split()[0])
num2 = float(str1.split()[1])
num3 = float(str1.split()[2])

str2 = input()
num4 = float(str2.split()[0])
num5 = float(str2.split()[1])
num6 = float(str2.split()[2])

result = num1 * num4 + num2 * num5 + num3 * num6

print(result)