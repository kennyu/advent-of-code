with open("input/in_07.txt", "r", encoding="utf-8") as f:
    lines = []
    lines2 = []

    for line in f:
        lines.append(list(line.strip()))
        lines2.append(list(line.strip()))

    lines.reverse()
    n = len(lines[0])
    prev = lines.pop()
    ans = 0

    while lines:
        next = lines.pop()
        for i in range(n):
            if prev[i] in ['S','|']:
                if next[i] == '^':
                    ans += 1
                    if i-1 >= 0:
                        next[i-1] = '|'
                    if i+1 < n:
                        next[i+1] = '|'
                elif  next[i] == '.':
                    next[i] = '|'

        prev = next

    print('Part 1: ', ans)


    lines2.reverse()
    curr = [0 if i == '.' else 1 for i in lines2.pop()]

    while lines2:
        next = [0 if i != '^' else '^' for i in lines2.pop()]
        for i, c in enumerate(curr):
            if type(c) is int:
                if next[i] == '^':
                    if i - 1 >= 0:
                        next[i-1] += c
                    if i + 1 < n:
                        next[i+1] += c
                else:
                    next[i] += c

        curr = next

    print('Part 2:', sum(curr))
