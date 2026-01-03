if __name__ == "__main__":
    test_file = False
    file = 'data/test-12.txt' if test_file else 'data/day-12.txt'

    with open(file, "r") as f:
        lines = f.readlines()

    grid = []
    for line in lines:
        grid.append(list(line.strip()))

    def points(grid, i, j, plot_type):
        coord = set()
        next = [(i,j)]
        while next:
            i, j = next.pop()
            coord.add((i,j))
            for di, dj in [(0,1), (0,-1), (1,0), (-1,0)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < len(grid) and 0 <= nj < len(grid[i]):
                    if grid[ni][nj] != plot_type or (ni, nj) in coord:
                        continue
                    next.append((ni, nj))

        return coord

    def perimeter(grid, pnts, plot_type):
        ret = 0
        for x, y in pnts:
            for di, dj in [(0,1), (0,-1), (1,0), (-1,0)]:
                ni, nj = x+di, y+dj
                if not 0 <= ni < len(grid) or not 0 <= nj < len(grid[i]) or grid[ni][nj] != plot_type:
                    ret += 1
        return ret

    total_price = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != '.':
                pnts = points(grid, i, j, grid[i][j])
                perim = perimeter(grid, pnts, grid[i][j])
                total_price += perim * len(pnts)
                for x,y in pnts:
                    grid[x][y] = '.'

    print(total_price)

    def sides(grid, pnts, plot_type):
        boundary = set()
        dir = [(0,1), (0,-1), (1,0), (-1,0)]
        for x, y in pnts:
            for i, d in enumerate(dir):
                di, dj = d
                ni, nj = x+di, y+dj
                if not 0 <= ni < len(grid) or not 0 <= nj < len(grid[0]) or grid[ni][nj] != plot_type:
                    boundary.add((i, ni,nj))

        # take continuous boundary points, check up, down, left and right for plot type

        checked = {0:set(), 1:set(), 2:set(), 3:set()}
        side = 0
        for b in boundary:
            i, ni, nj = b
            if (ni, nj) not in checked[i]:
                checked[i].add((ni, nj))
                side += 1

                if i == 0 or i == 1:
                    # check up and down boundary
                    n_up = ni
                    while (i, n_up + 1, nj) in boundary:
                        checked[i].add((n_up + 1, nj))
                        n_up += 1
                    n_down = ni
                    while (i, n_down - 1, nj) in boundary:
                        checked[i].add((n_down - 1, nj))
                        n_down -= 1
                else:
                    n_left = nj
                    while (i, ni, n_left - 1) in boundary:
                        checked[i].add((ni, n_left - 1))
                        n_left -= 1
                    n_right = nj
                    while (i, ni, n_right + 1) in boundary:
                        checked[i].add((ni, n_right + 1))
                        n_right += 1
        return side

    grid_b = []
    for line in lines:
        grid_b.append(list(line.strip()))

    discount_price = 0
    for i in range(len(grid_b)):
        for j in range(len(grid_b[i])):
            if grid_b[i][j] != '.':
                pnts = points(grid_b, i, j, grid_b[i][j])
                sds = sides(grid_b, pnts, grid_b[i][j])
                discount_price += sds * len(pnts)
                for x,y in pnts:
                    grid_b[x][y] = '.'

    print(discount_price)