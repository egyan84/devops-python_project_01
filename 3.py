# Шаг 1: читаем матрицу из файла
with open('input.txt', 'r') as f:
    lines = f.readlines()

matrix = []
for line in lines:
    if line.strip() != '':
        row = list(map(int, line.split()))
        matrix.append(row)

n = len(matrix)  # размер матрицы (предполагается квадратная)

# Создаём копию, чтобы можно было "стирать" фигуры (менять 1 на 0)
grid = [row[:] for row in matrix]  # копия

squares = 0
circles = 0

# Простая функция: стереть фигуру и собрать все её клетки
def erase_and_collect(i, j):
    # Список для хранения координат клеток фигуры
    cells = []
    # Стек для обхода (аналог рекурсии)
    stack = [(i, j)]
    grid[i][j] = 0  # сразу стираем, чтобы не вернуться
    cells.append((i, j))

    while stack:
        x, y = stack.pop()
        # Проверяем 4 соседа: вверх, вниз, влево, вправо
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n:
                if grid[nx][ny] == 1:
                    grid[nx][ny] = 0
                    stack.append((nx, ny))
                    cells.append((nx, ny))
    return cells

# Шаг 2: ищем все фигуры
for i in range(n):
    for j in range(n):
        if grid[i][j] == 1:
            # Нашли новую фигуру — собираем её
            figure = erase_and_collect(i, j)
            count = len(figure)

            # Находим границы фигуры
            rows = [cell[0] for cell in figure]
            cols = [cell[1] for cell in figure]
            min_r, max_r = min(rows), max(rows)
            min_c, max_c = min(cols), max(cols)

            width = max_c - min_c + 1
            height = max_r - min_r + 1
            area = width * height

            if count == area:
                squares += 1
            else:
                circles += 1

# Шаг 3: выводим результат
print(squares, circles)