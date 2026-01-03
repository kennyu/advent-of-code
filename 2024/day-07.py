if __name__ == "__main__":
    with open("data/day-07.txt", "r") as f:
        lines = f.readlines()

    def backtrack(target, score, nums, operators):
        if not nums:
            if score == target:
                return True
            return False

        val = nums.pop()
        ret = any(backtrack(target, op(score,val), nums, operators) for op in operators)
        nums.append(val)

        return ret

    score = 0
    for line in lines:
        operators = [lambda x,y: x+y, lambda x,y: x*y, lambda x,y: int(str(x)+str(y))]
        nums = [int(x.strip(':')) for x in line.split()]
        nums.reverse()
        target = nums.pop()
        first = nums.pop()
        if backtrack(target, first, nums, operators):
            score += target

    print(score)
