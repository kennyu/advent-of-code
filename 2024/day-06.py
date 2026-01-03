if __name__ == "__main__":
    with open("data/day-06.txt", "r") as f:
        lines = f.readlines()

    def solver(grid, x, y, d):
        direc = [(-1,0), (0,1), (1,0), (0,-1)]

        steps = 0
        while 0 <= x < len(grid) and 0 <= y < len(grid[0]):
            new_x, new_y = x+direc[d][0], y+direc[d][1]
            if new_x < 0 or new_x >= len(grid) or new_y < 0 or new_y >= len(grid[0]):
                steps += 1 if grid[x][y] != 'X' else 0
                grid[x][y] = 'X'
                break
            elif grid[new_x][new_y] == '#':
                d = (d+1)%4
            else:
                steps += 1 if grid[x][y] != 'X' else 0
                grid[x][y] = 'X'
                x,y = new_x, new_y
        return steps

    grid = []
    for line in lines:
        grid.append(list(line.strip()))

    x,y, d = 0,0,0
    direc = [(-1,0), (0,1), (1,0), (0,-1)]
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] in '^v<>':
                x,y = i,j
                d = '^>v<'.find(grid[i][j])
                break

    print(solver(grid, x, y, d))

    def loop(grid, x, y, d):
        direc = [(-1,0), (0,1), (1,0), (0,-1)]
        max_steps = len(grid)*len(grid[0])+1
        steps = 0
        while 0 <= x < len(grid) and 0 <= y < len(grid[0]) and steps < max_steps:
            new_x, new_y = x+direc[d][0], y+direc[d][1]
            if new_x < 0 or new_x >= len(grid) or new_y < 0 or new_y >= len(grid[0]):
                return False
            elif grid[new_x][new_y] == '#':
                d = (d+1)%4
            else:
                steps += 1
                x,y = new_x, new_y

        return True



    obstacles = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 'X':
                grid[i][j] = '#'
                if loop(grid, x, y, d):
                    obstacles += 1
                grid[i][j] = 'X'

    print(obstacles)
