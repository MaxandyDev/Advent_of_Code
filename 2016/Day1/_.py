rotation = 0
x, y = 0, 0
locations = set()
locations.add((x, y))
found_twice = False

with open("2016\Day1\input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip() 
        
        for direction in line.split(","):
            
            direction = direction.strip()
            turn = direction[0]
            steps = int(direction[1:])
            
            if turn == "L":
                rotation -= 90
                if rotation < 0:
                    rotation = 270
            else:  # turn == "R"
                rotation += 90
                if rotation >= 360:
                    rotation = 0
            
            for _ in range(steps):
                if rotation == 0:
                    y += 1
                elif rotation == 90:
                    x += 1
                elif rotation == 180:
                    y -= 1
                elif rotation == 270:
                    x -= 1
                
                if (x, y) in locations and not found_twice:
                    print(f"Die erste Position, die zweimal besucht wurde, ist: {abs(x) + abs(y)}")
                    found_twice = True

                locations.add((x, y))

        if not found_twice:
            print("Keine doppelt besuchte Position gefunden!")