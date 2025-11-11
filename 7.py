# Читаем размеры поля
n, m = map(int, input().split())

# Читаем поле
grid = []
for _ in range(n):
    row = list(map(int, input().split()))
    grid.append(row)

# Создаём таблицу dp — столько же строк и столбцов
dp = [[0] * m for _ in range(n)]

# Начальная клетка
dp[0][0] = grid[0][0]

# Заполняем первую строку (можно двигаться только вправо)
for j in range(1, m):
    dp[0][j] = dp[0][j-1] + grid[0][j]

# Заполняем первый столбец (можно двигаться только вниз)
for i in range(1, n):
    dp[i][0] = dp[i-1][0] + grid[i][0]

# Заполняем остальные клетки
for i in range(1, n):
    for j in range(1, m):
        # Берём максимум из верхней или левой клетки
        dp[i][j] = max(dp[i-1][j], dp[i][j-1]) + grid[i][j]

# Ответ — в правом нижнем углу
print(dp[n-1][m-1])