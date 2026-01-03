from collections import defaultdict

if __name__ == "__main__":
    file = 'data/test-10.txt' if True else 'data/day-10.txt'

    with open(file, "r") as f:
        input = f.readlines()

    grid = []
    for line in input:
        grid.append(list(line.strip()))

    def traverse(grid, i, j, goal, visited):
        if 0 <= i < len(grid) and 0 <= j < len(grid[0]) and grid[i][j] == str(goal):
            if goal == 9:
                visited.add((i,j))
                return

            traverse(grid, i-1, j, goal+1, visited)
            traverse(grid, i+1, j, goal+1, visited)
            traverse(grid, i, j-1, goal+1, visited)
            traverse(grid, i, j+1, goal+1, visited)


    topo_score = 0
    trail_end = defaultdict(set)
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            traverse(grid, i, j, 0, trail_end[(i,j)])
            topo_score += len(trail_end[(i,j)])

    print(topo_score)


    def count_traversals(grid, i, j, goal):
        score = 0
        if 0 <= i < len(grid) and 0 <= j < len(grid[0]) and grid[i][j] == str(goal):
            if goal == 9:
                return 1

            for d in [(-1,0),(1,0),(0,-1),(0,1)]:
                score += count_traversals(grid, i+d[0], j+d[1], goal+1)

        return score

    traverse_score = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            traverse_score += count_traversals(grid, i, j, 0)

    print(traverse_score)
