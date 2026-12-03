lines = []

with open("D:\\coding\\Advent_of_Code\\2015\\Day14\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            if not line:
                continue
            lines.append(line)
            
            
reindeers = []

class Reindeer:
    def __init__(self, name, speed, fly_time, rest_time):
        self.name = name
        self.speed = speed
        self.fly_time = fly_time
        self.rest_time = rest_time

    def distance_after(self, time):
        cycle_time = self.fly_time + self.rest_time
        full_cycles = time // cycle_time
        remaining_time = time % cycle_time
        flying_time = full_cycles * self.fly_time + min(remaining_time, self.fly_time)
        return flying_time * self.speed
    
    
for line in lines:
    parts = line.split()
    name = parts[0]
    speed = int(parts[3])
    fly_time = int(parts[6])
    rest_time = int(parts[-2])
    reindeer = Reindeer(name, speed, fly_time, rest_time)
    reindeers.append(reindeer)
    
for r in reindeers:
    print(f"{r.name}: {r.distance_after(2503)}")


def get_leading_reindeers(time):
    max_distance = 0
    leaders = []
    for r in reindeers:
        dist = r.distance_after(time)
        if dist > max_distance:
            max_distance = dist
            leaders = [r]
        elif dist == max_distance:
            leaders.append(r)
    return leaders

race: dict[str, int] = {}
for r in reindeers:
    race[r.name] = 0

for t in range(1, 2504):
    leaders = get_leading_reindeers(t)
    for r in leaders:
        race[r.name] += 1

print(race)
print(max(race.values()))