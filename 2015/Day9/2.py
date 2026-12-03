lines = []

with open("D:\\coding\\Advent_of_Code\\2015\\Day9\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            if not line:
                continue
            lines.append(line)

routes = []

class Route:
    def __init__(self, start, end, distance):
        self.start = start
        self.end = end
        self.distance = distance