lines = []

with open("D:\\coding\\Advent_of_Code\\2015\\Day13\\input.txt", "r", encoding="utf-8") as f:
        for line in f:
            if not line:
                continue
            lines.append(line)
            
            
class HappinessMap:
    def __init__(self):
        self.map = {}

    def add_relation(self, person1, person2, happiness):
        if person1 not in self.map:
            self.map[person1] = {}
        self.map[person1][person2] = happiness
        
        
happiness_map = HappinessMap()
        
for line in lines:
    parts = line.split()
    person1 = parts[0]
    person2 = parts[-1][:-1]
    happiness = int(parts[3])
    if parts[2] == "lose":
        happiness = -happiness
    happiness_map.add_relation(person1, person2, happiness)
    
    
def calculate_total_happiness(arrangement, happiness_map):
    total = 0
    for i in range(len(arrangement)):
        person1 = arrangement[i]
        person2 = arrangement[(i + 1) % len(arrangement)]
        total += happiness_map.map[person1][person2]
        total += happiness_map.map[person2][person1]
    return total

from itertools import permutations

people = list(happiness_map.map.keys())
max_happiness = max(calculate_total_happiness(arrangement, happiness_map) for arrangement in permutations(people))
print(max_happiness)

def add_self_to_happiness_map(happiness_map):
    for person in list(happiness_map.map.keys()):
        happiness_map.add_relation(person, "self", 0)
        happiness_map.add_relation("self", person, 0)

add_self_to_happiness_map(happiness_map)
people = list(happiness_map.map.keys())
max_happiness = max(calculate_total_happiness(arrangement, happiness_map) for arrangement in permutations(people))
print(max_happiness)