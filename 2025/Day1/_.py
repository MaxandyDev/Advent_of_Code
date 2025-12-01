dial = 50
count_zero_hits = 0

quest1 = False
if quest1:
    with open(r"C:\Veremennikov\Advent_of_Code\2025\Day1\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            direction = line[0]
            steps = int(line[1:])

            if direction == "L":
                dial = (dial - steps) % 100
            else:
                dial = (dial + steps) % 100

            if dial == 0:
                count_zero_hits += 1

    print(count_zero_hits)

else:
    with open(r"C:\Veremennikov\Advent_of_Code\2025\Day1\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            direction = line[0]
            steps = int(line[1:])

            for i in range(steps):
                if direction == "L":
                    dial -= 1
                    if dial < 0:
                        dial = 99

                else:  # "R"
                    dial += 1
                    if dial > 99:
                        dial = 0

                if dial == 0:
                    count_zero_hits += 1

    print(count_zero_hits)