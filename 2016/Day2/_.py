keypad= [
        [1,2,3],
        [4,5,6],
        [7,8,9]
]

keypad2 = [
    ["","","1","",""],
    ["","2","3","4",""],
    ["5","6","7","8","9"],
    ["","A","B","C",""],
    ["","","D","",""]
]

Pos = [2,0]

quest1 = True

if quest1:
    with open("2016/Day2/input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            
            for letter in line:
                if letter == "U":
                    new_r = Pos[0] - 1
                    if 0 <= new_r < 5 and keypad2[new_r][Pos[1]] != "":
                        Pos[0] = new_r

                elif letter == "D":
                    new_r = Pos[0] + 1
                    if 0 <= new_r < 5 and keypad2[new_r][Pos[1]] != "":
                        Pos[0] = new_r

                elif letter == "L":
                    new_c = Pos[1] - 1
                    if 0 <= new_c < 5 and keypad2[Pos[0]][new_c] != "":
                        Pos[1] = new_c

                elif letter == "R":
                    new_c = Pos[1] + 1
                    if 0 <= new_c < 5 and keypad2[Pos[0]][new_c] != "":
                        Pos[1] = new_c
            
            print(keypad2[Pos[0]][Pos[1]])
            
else:
    with open("2016\Day2\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            
            for letter in line:
                if letter == "U":
                    if Pos[0] == 0:
                        pass
                    else:
                        Pos[0] = Pos[0] -1
                        
                elif letter == "D":
                    if Pos[0] == 2:
                        pass
                    else:
                        Pos[0] = Pos[0] + 1
                        
                elif letter == "L":
                    if Pos[1] == 0:
                        pass
                    else:
                        Pos[1] = Pos[1] - 1
                        
                elif letter == "R":
                    if Pos[1] == 2:
                        pass
                    else:
                        Pos[1] = Pos[1] + 1
                        
            print(Pos)