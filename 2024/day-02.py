if __name__ == "__main__":
    with open("data/day-02.txt", "r") as f:
        lines = f.readlines()
        lines = [line.split() for line in lines]

    safe = 0

    def check(a,b, decreasing):
        if decreasing:
            return a > b and abs(a-b) <= 3
        else:
            return a < b and abs(a-b) <= 3

    for line in lines:
        arr = list(map(int, line))
        if len(arr) == 1:
            safe += 1

        decreasing = arr[-2] > arr[-1]
        while len(arr) > 1:
            last = arr.pop()
            if not check(arr[-1], last, decreasing):
                break
            elif check(arr[-1], last, decreasing) and len(arr) == 1:
                safe += 1

    print(safe)

    # Part B: Remove one element, if it is safe, add to safe pile

    corrected_safe = 0
    for line in lines:
        arr = list(map(int, line))
        if len(arr) == 1:
            safe += 1

        for i in range(len(arr)):
            marked_safe = False
            arr_ = list(arr)
            arr_.pop(i)
            decreasing = arr_[-2] > arr_[-1]
            while len(arr_) > 1:
                last = arr_.pop()
                if not check(arr_[-1], last, decreasing):
                    break
                elif check(arr_[-1], last, decreasing) and len(arr_) == 1:
                    corrected_safe += 1
                    marked_safe = True
            if marked_safe:
                break

    print(corrected_safe)
