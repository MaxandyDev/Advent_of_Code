def is_invalid_id(n: int) -> bool:
    s = str(n)
    if len(s) % 2 != 0:
        return False

    half = len(s) // 2
    return s[:half] == s[half:]


def sum_invalid_ids(input_line: str) -> int:
    total = 0
    ranges = input_line.split(",")

    for r in ranges:
        start, end = map(int, r.split("-"))

        for n in range(start, end + 1):
            if is_invalid_id(n):
                total += n

    return total

def is_invalid_id_part2(n: int) -> bool:
    s = str(n)
    length = len(s)

    for seq_len in range(1, length // 2 + 1):
        if length % seq_len != 0:
            continue

        seq = s[:seq_len]
        repeats = length // seq_len

        if seq * repeats == s and repeats >= 2:
            return True

    return False


def sum_invalid_ids_part2(input_line: str) -> int:
    total = 0
    ranges = input_line.split(",")

    for r in ranges:
        start, end = map(int, r.split("-"))

        for n in range(start, end + 1):
            if is_invalid_id_part2(n):
                total += n

    return total


with open("2025\Day2\input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()

        #print(sum_invalid_ids(line))
        print(sum_invalid_ids_part2(line))