lines = []

with open("D:\\coding\\Advent_of_Code\\2015\\Day8\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            lines.append(line)
           
code = 0
chars = 0

for line in lines:
    code += len(line)

    encoded = line.replace("\\", "\\\\").replace('"', '\\"')

    encoded = '"' + encoded + '"'

    chars += len(encoded)

print(chars - code)