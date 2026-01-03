with open("input/in_04.txt", "r", encoding="utf-8") as f:


    grid = []
    for line in f:
        line = line.strip()
        if not grid:
            grid.append(['.']*(len(line)+2))
        grid.append(['.'] + list(line) + ['.'])
    grid.append(['.']*(len(line)+2))

    roll_coor = set()
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] == '@':
                roll_coor.add((x,y))


    def helper(coordinates):
        d = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)]
        removable = []
        for coor in coordinates:
            x,y = coor
            if list(map(lambda p: (x+p[0],y+p[1]) in coordinates, d)).count(True) < 4:
                removable.append((x,y))
        return removable

    ans = 0

    free_rolls = helper(roll_coor)
    while free_rolls:
        ans += len(free_rolls)
        roll_coor.difference_update(free_rolls)
        free_rolls = helper(roll_coor)


    print(ans)