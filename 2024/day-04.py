if __name__ == "__main__":
    with open("data/day-04.txt", "r") as f:
        source = f.read()

    grid = []
    for line in source.split("\n"):
        grid.append(list(line))

    def search_grid(r, c, grid, word, d):
        if word == "":
            return True
        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
            return False
        if grid[r][c] == word[0] and search_grid(r+d[0], c+d[1], grid, word[1:], d):
            return True
        return False

    word = "XMAS"
    direction = [(0,1), (1,0), (-1,0), (0,-1), (1,1), (-1,-1), (1,-1), (-1,1)]
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            for d in direction:
                if search_grid(r,c,grid,word, d):
                    count += 1

    print(count)

    # find pattern such that from A, the diagonals form MAS in both diagonal directions

    x_mas_count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 'A':
                if r-1 >= 0 and r+1 < len(grid) and c-1 >= 0 and c+1 < len(grid[0]):
                    a = [ grid[r-1][c-1], grid[r+1][c+1] ]
                    b = [ grid[r+1][c-1], grid[r-1][c+1] ]
                    if 'M' in a and 'S' in a and 'M' in b and 'S' in b:
                        x_mas_count += 1
    print(x_mas_count)