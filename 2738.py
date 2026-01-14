height , width = map(int, input().split())
ary_a = [ list(map(int, input().split())) for _ in range(height)]
ary_b = [ list(map(int, input().split())) for _ in range(height)]

ary_c = [[ a+b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(ary_a,ary_b)]

for row in ary_c:
    print(*row)