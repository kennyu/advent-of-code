import re
if __name__ == "__main__":
    test_file = True
    file = 'data/test-14.txt' if test_file else 'data/day-14.txt'

    with open(file, "r") as f:
        lines = f.readlines()

    regex = re.compile(r"\D+(-?\d+),(-?\d+)\D+(-?\d+),(-?\d+)")

    pos = dict()
    vel = dict()
    for i in range(len(lines)):
        # y, x, vy, vx = regex.match(lines[i]).groups()
        y, x, vy, vx = regex.match(lines[i]).groups()
        pos[i] = (int(x), int(y))
        vel[i] = (int(vx), int(vy))

    print(len(pos))
    print('---computation---')

    #c, r = 101, 103
    c , r = 11, 7
    steps = 120
    print('--start--')
    grid = [[0 for _ in range(c)] for _ in range(r)]
    print(grid)
    for x,y in pos.values():
        grid[x][y] += 1
    for l in grid:
        print("".join(map(str,l)).replace('0', '.'))
    for s in range(steps):
        for i in range(len(pos)):
            pos[i] = (pos[i][0] + vel[i][0]) % r, (pos[i][1] + vel[i][1]) % c

        grid = [[0 for _ in range(c)] for _ in range(r)]
        for x,y in pos.values():
            grid[x][y] += 1

        if s + 1 == 101:
            print('-----step-----', s + 1)
            for l in grid:
                print("".join(map(str,l)).replace('0', '.'))



    # print(pos)
    # print('---quadrant calculation---')
        x_mid = r // 2
        y_mid = c // 2
        q = {0:0, 1:0, 2:0, 3:0}
        for i in range(len(pos)):
            if pos[i][0] < x_mid and pos[i][1] < y_mid:
                q[0] += 1
            elif pos[i][0] < x_mid and pos[i][1] > y_mid:
                q[1] += 1
            elif pos[i][0] > x_mid and pos[i][1] < y_mid:
                q[2] += 1
            elif pos[i][0] > x_mid and pos[i][1] > y_mid:
                q[3] += 1

        score = 1
        for i in range(4):
            score *= q[i]
        if score == 12:
            print('-----step-----', s + 1)
            for l in grid:
                print("".join(map(str,l)).replace('0', '.'))

    print(q)
    print('score', score)
