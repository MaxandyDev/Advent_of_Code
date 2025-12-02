zeile = ""
floor = 0
quest1 = False

if quest1:

    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day1\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            zeile += line
            
        up = zeile.count("(")
        down = zeile.count(")")
        
        floor += up
        floor -= down
        
        print(floor)
else:
    start = 0
    position = 0
    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day1\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            zeile += line
            
    for symbol in zeile:
        if symbol == "(":
            start += 1
        else:
            start -= 1
        
        position += 1
        
        if start == -1:
            print(position)
            break
