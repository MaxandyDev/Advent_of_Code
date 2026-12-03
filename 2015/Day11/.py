input = "hepxcrrq"
input2 = "hepxxyzz"

err = ["i", "o", "l"]

def next_password(pw):
    pw = list(pw)
    i = len(pw) - 1
    while i >= 0:
        if pw[i] == "z":
            pw[i] = "a"
            i -= 1
        else:
            pw[i] = chr(ord(pw[i]) + 1)
            break
    return "".join(pw)

def is_valid(pw):
    if any(c in pw for c in err):
        return False

    has_straight = False
    for i in range(len(pw) - 2):
        if ord(pw[i]) + 1 == ord(pw[i + 1]) and ord(pw[i]) + 2 == ord(pw[i + 2]):
            has_straight = True
            break
    if not has_straight:
        return False

    pairs = set()
    i = 0
    while i < len(pw) - 1:
        if pw[i] == pw[i + 1]:
            pairs.add(pw[i])
            i += 1
        i += 1
    if len(pairs) < 2:
        return False

    return True

def find_next_valid_password(pw):
    while True:
        pw = next_password(pw)
        if is_valid(pw):
            return pw

print(find_next_valid_password(input))
print(find_next_valid_password(input2))