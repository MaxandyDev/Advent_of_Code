input = "3113322113"

test = "132123222113"

def look_and_say(inp) -> str:
    result = ""
    i = 0
    while i < len(inp):
        count = 1
        while i + 1 < len(inp) and inp[i] == inp[i + 1]:
            count += 1
            i += 1
        result += str(count) + inp[i]
        i += 1
    return result

for _ in range(40):
    input = look_and_say(input)
print(len(input))

input = "3113322113"

for _ in range(50):
    input = look_and_say(input)
print(len(input))