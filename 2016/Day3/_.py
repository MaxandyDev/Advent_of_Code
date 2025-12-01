def is_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a

triangles = []
count = 0

with open("2016/Day3/input.txt", "r", encoding="utf-8") as f:
    rows = [list(map(int, line.split())) for line in f]

for i in range(0, len(rows), 3):
    col1 = rows[i][0], rows[i+1][0], rows[i+2][0]
    col2 = rows[i][1], rows[i+1][1], rows[i+2][1]
    col3 = rows[i][2], rows[i+1][2], rows[i+2][2]

    for a, b, c in (col1, col2, col3):
        if is_triangle(a, b, c):
            count += 1

print(count)
