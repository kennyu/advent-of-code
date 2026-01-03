if __name__ == "__main__":
    with open("data/day-01.txt", "r") as f:
        lines = f.readlines()
        lines = [line.split() for line in lines]

        col = [[],[]]
        for line in lines:
            col[0].append(int(line[0]))
            col[1].append(int(line[1]))

        col[0].sort()
        col[1].sort()

        diff = 0
        for i in range(len(col[0])):
            print(col[0][i], col[1][i])
            diff += abs(col[0][i] - col[1][i])

        print(diff)

    with open("data/day-01.txt", "r") as f:
        lines = f.readlines()
        lines = [line.split() for line in lines]

        col = []
        count = defaultdict(int)

        for line in lines:
            col.append(int(line[0]))
            count[int(line[1])] += 1

        score = 0
        for c in col:
            score += c * count[c]

        print(score)