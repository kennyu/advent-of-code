import re

if __name__ == "__main__":
    test_file = False
    file = 'data/test-13.txt' if test_file else 'data/day-13.txt'

    with open(file, "r") as f:
        lines = f.readlines()

    for i in range(len(lines)):
        lines[i] = lines[i].strip()

    regex = re.compile(r"\D+(\d+),\D+(\d+)")

    claw_input = []
    for line in lines:
        if regex.match(line):
            x, y = regex.match(line).groups()
            claw_input.append((int(x), int(y)))

    def solver(a, b, goal, cost_a, cost_b):

        min_spend = float('inf')
        for bi in range(101):
            for ai in range(101):
                if ai*a[0]+bi*b[0] == goal[0] and ai*a[1]+bi*b[1] == goal[1]:
                    min_spend = min(min_spend, cost_a*ai + cost_b*bi)

        return min_spend if min_spend != float('inf') else 0


    token_spend = 0
    for i in range(0,len(claw_input),3):
        token_spend += solver(*claw_input[i:i+3], 3, 1)

    print(token_spend)


    def solver_large(a, b, goal, cost_a, cost_b, offset=10000000000000):
        ax, ay = a
        bx, by = b
        x = goal[0] + offset
        y = goal[1] + offset

        D = bx * ay - by * ax

        if D == 0:
            return 0

        numA = bx * y - by * x
        numB = ay * x - ax * y

        if numB % D != 0 or numA % D != 0:
            return 0

        A = numA // D
        B = numB // D

        if A >= 0 and B >= 0:
            return A*cost_a + B*cost_b
        else:
            return 0

    token_spend = 0
    for i in range(0,len(claw_input),3):
        ans = solver_large(*claw_input[i:i+3], 3, 1)
        token_spend += ans


    print(token_spend)
