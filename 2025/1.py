# Basic line-by-line reading
# with open("input/tst_01.txt", "r", encoding="utf-8") as f:
with open("input/in_01.txt", "r", encoding="utf-8") as f:
    ans = 0
    curr = 50

    for line in f:
        line = line.strip()
        shift = int(line[1:])

        # count the full rotations
        if shift >= 100:
            ans += shift // 100
            shift %= 100

        # count the partial rotations
        prev = curr
        if shift != 0:
            curr += shift if 'R' in line else -shift

            # if rotate past 0 AND does not start at 0
            if (curr <= 0 or curr > 99) and prev != 0:
                ans += 1
            curr %= 100

    print(ans)
