from collections import defaultdict
if __name__ == "__main__":
    file = 'data/test-11.txt' if False else 'data/day-11.txt'

    with open(file, "r") as f:
        input = f.read()

    def recurse(stones, depth):
        if depth == 0:
            return sum(stones.values())
        else:
            new = defaultdict(int)
            for s in stones.keys():
                if s == 0:
                    new[1] += stones[s]
                elif len(str(s)) % 2 == 0:
                    left = int(str(s)[:len(str(s))//2])
                    right = int(str(s)[len(str(s))//2:])
                    new[left] += stones[s]
                    new[right] += stones[s]
                else:
                    new[s*2024] += stones[s]
            return recurse(new, depth - 1)

    stones = list(map(int, input.strip().split()))
    stones_dict = defaultdict(int)
    for s in stones:
        stones_dict[s] += 1

    print(stones)
    print(recurse(stones_dict, 25))
    print(recurse(stones_dict, 75))
