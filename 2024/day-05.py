from functools import cmp_to_key

if __name__ == "__main__":
    with open("data/day-05.txt", "r") as f:
        lines = f.readlines()

    order = set()
    for line in lines:
        if '|' in line:
            order.add(line.strip())

    def is_valid(arr):
        valid = True
        for i in range(1,len(arr)):
            if str(arr[i-1]) + '|' + str(arr[i]) not in order:
                valid = False
                break
        return valid

    score = 0
    for line in lines:
        if ',' in line:
            arr = [ int(x) for x in line.split(',') ]
            if is_valid(arr):
                score += arr[len(arr) // 2]

    print(score)

    def valid_ordering(arr):
        main = []
        alt = []
        #print('original', arr)
        while arr:
            a = arr.pop()
            if not main or str(main[-1]) + '|' + str(a) in order:
                main.append(a)
            elif main:
                while main and str(main[-1]) + '|' + str(a) not in order:
                    alt.append(main.pop())
                main.append(a)
                alt.reverse()
                main.extend(alt)
                alt = []
        #print('fixed', main)
        return main


    def compare(a, b):
        return -1 if str(a) + '|' + str(b) in order else 1


    fixed_score = 0

    for line in lines:
        if ',' in line:
            arr = [ int(x) for x in line.split(',') ]
            if not is_valid(arr):
                fixed = sorted(arr, key=cmp_to_key(compare))
                fixed_score += fixed[len(fixed)//2]

    print(fixed_score)
