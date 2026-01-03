with open("input/in_09.txt", "r", encoding="utf-8") as f:

    def area(a,b):
        x1, y1 = a
        x2, y2 = b
        i = abs(x1-x2)+1
        j = abs(y1-y2)+1
        return i*j

    coord = []
    for line in f:
        x,y = list(map(int, line.strip().split(',')))
        coord.append((x,y))

    n = len(coord)
    ans = 0
    for i in range(n-1):
        for j in range(i+1,n):
            
            ans = max(ans, area(coord[i], coord[j]))

    print('Part 1:', ans)

    # Find the width - leftmost and rightmost x
    # As you connect the points, if it traveres, add a point to the array. 
    # At the end, connect each pair as a range 
    #
    