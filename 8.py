# Читаем количество чисел
n = int(input())

# Создаём пустое множество для хранения уникальных чисел
unique_numbers = set()

# Читаем n чисел и добавляем их в множество
for _ in range(n):
    number = int(input())
    unique_numbers.add(number)

# Выводим количество различных чисел
print(len(unique_numbers))