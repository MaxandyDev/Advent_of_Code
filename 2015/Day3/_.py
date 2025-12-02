quest1 :bool = False
presents = 0
if quest1:
    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day3\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            positions = []
            x = 0
            y = 0
            positions.append([x,y])
            presents = 0
            presents = presents + 1
            for move in line:
                if move == "^":
                    y += 1
                if move == "v":
                    y -= 1
                if move == "<":
                    x -= 1
                if move == ">":
                    x += 1
                
                position = [x,y]
                if position not in positions:
                    presents += 1
                positions.append(position)
            print(presents)
            
        
else:
    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day3\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            positions = set()
            positions.add((0,0))
            presents = 1
            xSanta = 0
            ySanta = 0
            xRobo = 0
            yRobo = 0
            bSanta = True

            for move in line:
                if bSanta:
                    if move == "^": ySanta += 1
                    elif move == "v": ySanta -= 1
                    elif move == "<": xSanta -= 1
                    elif move == ">": xSanta += 1
                    position = (xSanta, ySanta)
                else:
                    if move == "^": yRobo += 1
                    elif move == "v": yRobo -= 1
                    elif move == "<": xRobo -= 1
                    elif move == ">": xRobo += 1
                    position = (xRobo, yRobo)

                bSanta = not bSanta
                if position not in positions:
                    presents += 1
                positions.add(position)
                
            print(presents)