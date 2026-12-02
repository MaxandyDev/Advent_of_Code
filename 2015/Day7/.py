

commands = ["AND", "OR", "LSHIFT", "RSHIFT", "NOT"]
lines = []

values: dict[str, int|None] = {}

with open("D:\\coding\\Advent_of_Code\\2015\\Day7\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            lines.append(line)
            if "->" in line:
                command, value = line.split("->")
                value = value.strip()
                values[value] = None

while values["a"] is None:
    for line in lines:
        if "AND" in line:
            line = line.split("->")
            a, b = line[0].strip().split("AND")
            x = line[1].strip()
            if a.strip().isdigit():
                a = int(a.strip())
            else:
                a = values[a.strip()]
            if b.strip().isdigit():
                b = int(b.strip())
            else:
                b = values[b.strip()]
            if a is None or b is None:
                continue
            values[x] = a & b

        elif "OR" in line:
            line = line.split("->")
            a, b = line[0].strip().split("OR")
            x = line[1].strip()
            if a.strip().isdigit():
                a = int(a.strip())
            else:
                a = values[a.strip()]
            if b.strip().isdigit():
                b = int(b.strip())
            else:
                b = values[b.strip()]
            if a is None or b is None:
                continue
            values[x] = a | b
            
        elif "LSHIFT" in line:
            line = line.split("->")
            a, b = line[0].strip().split("LSHIFT")
            x = line[1].strip()
            if a.strip().isdigit():
                a = int(a.strip())
            else:
                a = values[a.strip()]
            if b.strip().isdigit():
                b = int(b.strip())
            else:
                b = values[b.strip()]
            if a is None or b is None:
                continue
            values[x] = a << b
        
        elif "RSHIFT" in line:
            line = line.split("->")
            a, b = line[0].strip().split("RSHIFT")
            x = line[1].strip()
            if a.strip().isdigit():
                a = int(a.strip())
            else:
                a = values[a.strip()]
            if b.strip().isdigit():
                b = int(b.strip())
            else:
                b = values[b.strip()]
            if a is None or b is None:
                continue
            values[x] = a >> b
        
        elif "NOT" in line:
            line = line.split("->")
            a, b = line[0].strip().split("NOT")
            x = line[1].strip()
            b = values[b.strip()]
            if b is not None:
                values[x] = ~b
        else:
            line = line.split("->")
            command, value = line[0].strip(), line[1].strip()
            if command.isdigit():
                values[value] = int(command)
            else:
                values[value] = values[command] if command in values else None


print(values["a"])