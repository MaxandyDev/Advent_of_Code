lines = []

with open("D:\\coding\\Advent_of_Code\\2015\\Day8\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            lines.append(line)
           
chars = 0 
code = 0
            
for line in lines:
    code += len(line)
    count = 0
    while len(line) > 0:
        a = line[0]
        b = line[1] if len(line) > 1 else None
        if b is not None:
            print(f"a: {a}, b: {b}, line: {line}, add: {a+b}")
        if b == None:
            count += 1
            line = line[1:]
        elif a + b == '\\\\':
            print("TRUE \\")
            count += 1
            line = line[2:]
        elif a + b == '\\"':
            print("TRUE \"")
            count += 1
            line = line[2:]
        elif a + b == '\\x':
            print("TRUE \\x")
            count += 1
            line = line[4:]
        else:
            count += 1
            line = line[1:]
            
    chars += count - 2
    print()
    print("-----------------------------------")
    print()
    
print(code - chars)