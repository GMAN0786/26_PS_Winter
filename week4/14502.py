import sys

n, m = map(int, sys.stdin.readline().split())

data = []
for _ in range(n):
    data.append(list(map(int, sys.stdin.readline().split())))

tmp = [[0] * m for _ in range(n)]


def virusCheck(x, y):
    if (x >= 0) and (n > x) and (y >= 0) and (m > y):
        if tmp[x][y] == 0:
            return True
    return False


def virus(x, y):
    if virusCheck(x + 1, y):
        tmp[x + 1][y] = 2
        virus(x + 1, y)
    if virusCheck(x, y + 1):
        tmp[x][y + 1] = 2
        virus(x, y + 1)
    if virusCheck(x - 1, y):
        tmp[x - 1][y] = 2
        virus(x - 1, y)
    if virusCheck(x, y - 1):
        tmp[x][y - 1] = 2
        virus(x, y - 1)


def get_safe_area():
    count = 0
    for i in range(n):
        for j in range(m):
            if tmp[i][j] == 0:
                count += 1
    return count


max_val = 0

for i in range(n * m):
    r1, c1 = i // m, i % m
    if data[r1][c1] != 0: continue

    for j in range(i + 1, n * m):
        r2, c2 = j // m, j % m
        if data[r2][c2] != 0: continue

        for k in range(j + 1, n * m):
            r3, c3 = k // m, k % m
            if data[r3][c3] != 0: continue

            for r in range(n):
                for c in range(m):
                    tmp[r][c] = data[r][c]

            tmp[r1][c1] = 1
            tmp[r2][c2] = 1
            tmp[r3][c3] = 1

            for r in range(n):
                for c in range(m):
                    if tmp[r][c] == 2:
                        virus(r, c)

            max_val = max(max_val, get_safe_area())

print(max_val)