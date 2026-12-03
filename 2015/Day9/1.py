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


for line in lines:
    parts = line.split()
    start = parts[0]
    end = parts[2]
    distance = int(parts[4])
    route = Route(start, end, distance)
    routes.append(route)

cities = set()
for route in routes:
    cities.add(route.start)
    cities.add(route.end)
    
cities = list(cities)

paths: list[int] = []

for city in cities:
    start = city
    visited = set()
    visited.add(start)
    distance = 0
    copyCities = cities.copy()
    copyCities.remove(start)
    while len(copyCities) > 0:
        nextCity: str|None = None
        nextDistance: int|None = None
        for route in routes:
            if route.start == start and route.end in copyCities:
                if nextDistance is None or route.distance < nextDistance:
                    nextCity = route.end
                    nextDistance = route.distance
            elif route.end == start and route.start in copyCities:
                if nextDistance is None or route.distance < nextDistance:
                    nextCity = route.start
                    nextDistance = route.distance
        if nextCity is None:
            break
        start = nextCity
        visited.add(start)
        distance += nextDistance
        copyCities.remove(start)
    paths.append(distance)
    

print(min(paths))