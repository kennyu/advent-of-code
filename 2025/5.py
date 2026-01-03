with open("input/in_05.txt", "r", encoding="utf-8") as f:

    intervals = []
    ids = []
    for line in f:
        line = line.strip()
        if '-' in line:
            intervals.append( list(map(int, line.split('-'))))
        elif line:
            ids.append(int(line))

    # order by the start of the range
    intervals.sort()
    intervals.reverse()
    combined_intervals = []

    while intervals:
        curr = intervals.pop()
        prev = combined_intervals[-1] if combined_intervals else []
        if prev and prev[-1] >= curr[0]:
            prev[-1] = max(prev[-1], curr[-1])
        else:
            combined_intervals.append(curr)

    def search(i, intervals):
        n = len(intervals)
        start, end = 0, n-1
        mid = None
        while start <= end:
            mid = start + (end - start) // 2
            lo, hi = intervals[mid]
            if i < lo:
                end = mid - 1
            elif i > hi:
                start = mid + 1
            else:
                return True

        return False

    ans = 0
    for i in ids:
        ans += 1 if search( i , combined_intervals) else 0

    ans2 = 0
    for c in combined_intervals:
        ans2 += c[1]-c[0] + 1

    print('part 1: ', ans)
    print('part 2: ', ans2)

