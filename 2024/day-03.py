import re
from functools import reduce

if __name__ == "__main__":
    with open("data/day-03.txt", "r") as f:
        source = f.read()

    regex = re.compile(r"mul\((\d{1,3}),(\d{1,3})\)")
    score = 0
    for match in regex.finditer(source):
        score += int(match.group(1)) * int(match.group(2))

    print(score)

    def score_enabled_mul(source):
        regex = re.compile(r"don't\(\)|do\(\)|mul\((\d{1,3}),(\d{1,3})\)")
        score = 0
        enabled = True

        for match in regex.finditer(source):
            token = match.group(0)
            if token == "do()":
                enabled = True
            elif token == "don't()":
                enabled = False
            elif enabled:
                score += int(match.group(1)) * int(match.group(2))
        return score

    print(score_enabled_mul(source))
