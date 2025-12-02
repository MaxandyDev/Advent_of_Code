quest1 :bool = True

quest1 = False
paper = 0

if quest1:
    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day2\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            parts = line.split("x")
            l, w, h = map(int, parts)
            
            surface_area = 2*l*w + 2*w*h + 2*h*l
            
            smallest_side = min(l*w, w*h, h*l)
            paper += surface_area + smallest_side

    print(paper)

else:
    ribbon = 0

    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day2\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            parts = list(map(int, line.split("x")))
            parts.sort()
            smallest_perimeter = 2 * (parts[0] + parts[1])
            
            # Volumen für die Schleife
            bow = parts[0] * parts[1] * parts[2]
            
            # Gesamtband
            ribbon += smallest_perimeter + bow

    print(ribbon)