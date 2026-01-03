import heapq
from functools import reduce

with open("input/in_08.txt", "r", encoding="utf-8") as f:
    def dist(c,d):
        x1,y1,z1 = c
        x2,y2,z2 = d
        return (x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2

    coord = dict()
    idx = 0
    for line in f:
        coord[ idx ] = tuple(map(int, line.strip().split(',')) )
        idx += 1

    n = len(coord)
    min_dist = []
    for i in range(n-1):
        for j in range(i+1, n):
            a,b = coord[i], coord[j]
            d = dist(a,b)
            if len(min_dist) < 10:
                heapq.heappush(min_dist, (-d, i, j))
            elif d < -min_dist[0][0]:
                heapq.heapreplace(min_dist, (-d, i, j))

    print(min_dist)

    forward = dict([(i,set([i])) for i in range(n)]) # x is parent of [x,y]
    backward = dict([(i,i) for i in range(n)]) # a is child of b


    def connect(i,j):
        global forward, backward
        parent = backward[min(i,j)]
        child = backward[max(i,j)]

        if parent == child:   # already same circuit; do nothing
            return
        forward[parent] = forward[parent].union(forward[child])

        for c in forward[child]:
            backward[c] = parent

        del forward[child]

    for _, x, y in min_dist:
        print('connecting ', coord[x], coord[y])
        connect(x,y)


    arr = []
    for v in forward.values():
        arr.append(len(v))

    arr.sort(reverse=True)

    result = reduce(lambda x, y: x * y, arr[:3])
    print('Part 1:', result)

    distances = []
    for i in range(n-1):
        for j in range(i+1, n):
            a,b = coord[i], coord[j]
            d = dist(a,b)
            heapq.heappush(distances, (d, i, j))

    forward = dict([(i,set([i])) for i in range(n)]) # x is parent of [x,y]
    backward = dict([(i,i) for i in range(n)]) # a is child of b

    while distances:
        _, x, y = heapq.heappop(distances)

        connect(x,y)
        if len(forward) == 1:
            a, b = coord[x], coord[y]
            print('Part 2:', a[0]*b[0] )
            break