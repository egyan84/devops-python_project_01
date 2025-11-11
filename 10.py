try:
    first_line = input().split()
    if len(first_line) != 2:
        print("Incorrect input.")
        exit()

    N = int(first_line[0])
    T = int(first_line[1])
    if N <= 0 or T <= 0:
        print("Incorrect input.")
        exit()

    machines = []
    for _ in range(N):
        parts = input().split()
        if len(parts) != 3:
            print("Incorrect input.")
            exit()

        year = int(parts[0])
        cost = int(parts[1])
        time = int(parts[2])

        if year <= 0 or cost <= 0 or time <= 0:
            print("Incorrect input.")
            exit()

        machines.append((year, cost, time))

except (ValueError, EOFError):
    print("Incorrect input.")
    exit()

# Группируем по году
by_year = {}
for year, cost, time in machines:
    if year not in by_year:
        by_year[year] = []
    by_year[year].append((cost, time))

min_cost = None

for apps in by_year.values():
    n = len(apps)
    for i in range(n):
        for j in range(i + 1, n):
            c1, t1 = apps[i]
            c2, t2 = apps[j]
            if t1 + t2 == T:
                total = c1 + c2
                if min_cost is None or total < min_cost:
                    min_cost = total

if min_cost is None:
    print("Incorrect input.")
else:
    print(min_cost)