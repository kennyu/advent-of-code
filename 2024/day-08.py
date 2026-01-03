from collections import defaultdict

if __name__ == "__main__":
    with open("data/day-08.txt", "r") as f:
        lines = f.readlines()

    grid = []
    attenna = defaultdict(list)
    for i in range(len(lines)):
        grid.append(list(lines[i].strip()))
        for j in range(len(grid[-1])):
            if grid[i][j] != '.':
                attenna[grid[i][j]].append((i, j))

    def calc_anticoords(point1, point2, x_min, x_max, y_min, y_max):
        x1, y1 = point1
        x2, y2 = point2
        x_diff = x1-x2
        y_diff = y1-y2

        ret = []
        x0, y0 = x1 + x_diff, y1 + y_diff
        x3, y3 = x2 - x_diff, y2 - y_diff
        if x_min <= x0 <= x_max and y_min <= y0 <= y_max:
            ret.append((x0, y0))
        if x_min <= x3 <= x_max and y_min <= y3 <= y_max:
            ret.append((x3, y3))
        return ret


    antinode_pos = set()
    for key in attenna.keys():
        coords = attenna[key]
        for i in range(len(coords)-1):
            for j in range(i+1, len(coords)):
                anticoords = calc_anticoords(coords[i], coords[j], 0, len(grid)-1, 0, len(grid[0])-1)
                for x in anticoords:
                    antinode_pos.add(x)

    print(len(antinode_pos))


    def cal_resonance_coords(point1, point2, x_min, x_max, y_min, y_max):
        x1, y1 = point1
        x2, y2 = point2
        x_diff = x1-x2
        y_diff = y1-y2

        ret = []
        x0 = x1 + x_diff
        y0 = y1 + y_diff
        while x_min <= x0 <= x_max and y_min <= y0 <= y_max:
            ret.append((x0, y0))
            x0 += x_diff
            y0 += y_diff

        x3 = x2 - x_diff
        y3 = y2 - y_diff
        while x_min <= x3 <= x_max and y_min <= y3 <= y_max:
            ret.append((x3, y3))
            x3 -= x_diff
            y3 -= y_diff
        return ret

    resonance_pos = set()
    for key in attenna.keys():
        coords = attenna[key]
        for i in range(len(coords)-1):
            for j in range(i+1, len(coords)):
                resonance_coords = cal_resonance_coords(coords[i], coords[j], 0, len(grid)-1, 0, len(grid[0])-1)
                for x in resonance_coords:
                    resonance_pos.add(x)
                resonance_pos.add(coords[i])
                resonance_pos.add(coords[j])

    print(len(resonance_pos))
