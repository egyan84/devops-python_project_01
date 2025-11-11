s = input().strip()

# Проверка 1: пустая строка
if s == '':
    print("Incorrect input")
    exit()

# Проверка 2: разрешённые символы
allowed = '0123456789.+-'
for char in s:
    if char not in allowed:
        print("Incorrect input")
        exit()

# Проверка 3: слишком много знаков или точек
if s.count('+') + s.count('-') > 1:
    print("Incorrect input")
    exit()
if s.count('.') > 1:
    print("Incorrect input")
    exit()

# Проверка 4: знак не в начале
if ('+' in s and s[0] != '+') or ('-' in s and s[0] != '-'):
    print("Incorrect input")
    exit()

# Проверка 5: только знак или только точка
if s in ['+', '-', '.', '+.', '-.']:
    print("Incorrect input")
    exit()

# Убираем знак, если есть
if s[0] == '+' or s[0] == '-':
    body = s[1:]
else:
    body = s

# Проверка 6: после знака ничего нет или только точка
if body == '' or body == '.':
    print("Incorrect input")
    exit()

# Делим на части до и после точки
if '.' in body:
    parts = body.split('.')
    int_part = parts[0]
    frac_part = parts[1]
else:
    int_part = body
    frac_part = ''

# Проверка 7: каждая часть должна быть пустой или из цифр
def is_digits_or_empty(x):
    return x == '' or x.isdigit()

if not is_digits_or_empty(int_part) or not is_digits_or_empty(frac_part):
    print("Incorrect input")
    exit()

# Если обе части пустые — это "."
if int_part == '' and frac_part == '':
    print("Incorrect input")
    exit()

# Теперь преобразуем в число вручную
# Целая часть
integer = 0
for ch in int_part:
    integer = integer * 10 + (ord(ch) - ord('0'))

# Дробная часть
fraction = 0.0
divisor = 1.0
for ch in frac_part:
    divisor /= 10
    fraction += (ord(ch) - ord('0')) * divisor

number = integer + fraction

# Применяем знак
if s[0] == '-':
    number = -number

result = number * 2

# Выводим с тремя знаками после запятой
print(f"{result:.3f}")