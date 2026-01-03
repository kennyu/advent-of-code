from functools import reduce

with open("input/in_06.txt", "r", encoding="utf-8") as f:

    lines = []
    lines2 = []
    for line in f:
        lines.append(line.strip().split())
        lines2.append(line)

    ops = list(lines.pop())
    nums = zip( *iter(lines),)

    def helper(ops, nums):
        ans = 0
        for i, arr in enumerate(nums):
            arr = map(int, arr)
            if ops[i] == '+':
                ans += reduce(lambda x,y: x+y, arr)
            elif ops[i] == '*':
                ans += reduce(lambda x,y: x*y, arr)
        return ans

# ----------------------------------------------------------------------
    # remove the operator row
    lines2.pop()
    col_view = zip( *iter(lines2))

    nums2 = [[] for _ in range(len(ops))]
    curr = 0

    for col in col_view:
        num = ''.join([i for i in col]).strip()
        if num:
            nums2[curr].append( int(num) )
        else:
            curr += 1

    print('Part 1: ', helper(ops, nums))
    print('Part 2: ', helper(ops, nums2))