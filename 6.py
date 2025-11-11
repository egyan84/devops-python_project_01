import json

# Шаг 1: читаем содержимое файла
try:
    with open('input.txt', 'r', encoding='utf-8') as f:
        content = f.read()
except FileNotFoundError:
    print("Empty file.")
    exit()

# Проверка: пустой файл?
if content.strip() == '':
    print("Empty file.")
    exit()

# Шаг 2: парсим JSON
try:
    data = json.loads(content)
except json.JSONDecodeError:
    print("Incorrect json")
    exit()

# Шаг 3: проверяем, что data — словарь
if not isinstance(data, dict):
    print("Incorrect json")
    exit()

# Шаг 4: получаем list1 и list2
list1 = data.get("list1")
list2 = data.get("list2")

# Проверяем, что оба поля существуют и являются списками
if not isinstance(list1, list) or not isinstance(list2, list):
    print("Incorrect json")
    exit()

# Шаг 5: проверяем каждый фильм
def valid_film(f):
    return (
        isinstance(f, dict) and
        'title' in f and 'year' in f and
        isinstance(f['title'], str) and
        isinstance(f['year'], int) and
        f['year'] >= 0
    )

for film in list1 + list2:
    if not valid_film(film):
        print("Incorrect json")
        exit()

# Шаг 6: сливаем два отсортированных списка
i, j = 0, 0
merged = []

while i < len(list1) and j < len(list2):
    if list1[i]['year'] <= list2[j]['year']:
        merged.append(list1[i])
        i += 1
    else:
        merged.append(list2[j])
        j += 1

# Добавляем остатки
merged.extend(list1[i:])
merged.extend(list2[j:])

# Шаг 7: выводим результат
result = {"list0": merged}
print(json.dumps(result, ensure_ascii=False, indent=2))