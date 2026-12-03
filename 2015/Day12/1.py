import json

with open("D:\\coding\\Advent_of_Code\\2015\\Day12\\input.json") as f:
    data = json.load(f)
    
def sum_numbers(obj):
    if isinstance(obj, int):
        return obj
    elif isinstance(obj, list):
        return sum(sum_numbers(x) for x in obj)
    elif isinstance(obj, dict):
        return sum(sum_numbers(v) for v in obj.values())
    return 0

print(sum_numbers(data))