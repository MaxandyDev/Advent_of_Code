quest1 :bool = False
disallowed = ["ab", "cd", "pq", "xy"]
vowels = "aeiou"

goodStrings = 0

if quest1:
    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day5\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            disquali = False

            for combination in disallowed:
                if combination in line:
                    disquali = True
                    break
            
            if disquali:
                continue

            count = 0
            for vowel in vowels:
                count += line.count(vowel)

            if count < 3:
                continue

            has_double = False
            for i in range(0, len(line) - 1):
                if line[i] == line[i+1]:
                    has_double = True
                    break

            if not has_double:
                continue

            goodStrings += 1

    print(goodStrings)
                    
            
else:
    with open("C:\\Veremennikov\\Advent_of_Code\\2015\\Day5\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            has_pair = False
            for i in range(len(line) - 1):
                pair = line[i:i+2]
                if pair in line[i+2:]:
                    has_pair = True
                    break

            if not has_pair:
                continue

            has_repeat = any(line[i] == line[i+2] for i in range(len(line) - 2))

            if not has_repeat:
                continue

            goodStrings += 1

    print(goodStrings)
