
def is_repeating_twice(num):
    num = str(num)
    n = len(num)
    if len(num) % 2 == 0 and num[0:n//2] == num[n//2:]:
        return True
    return False

def is_repeating(num):
    num = str(num)
    n = len(num)
    repeating = False
    # can repeat up to n times
    for i in range(2,n+1):
        # can num be split into i chunks?
        if n % i == 0:
            k = n // i
            chunks = list(zip(*[iter(num)] * k))
            first = chunks[0]
            if all(map(lambda x: x == first, chunks)):
                return True


    return repeating

# with open("input/tst_02.txt", "r", encoding="utf-8") as f:
with open("input/in_02.txt", "r", encoding="utf-8") as f:

    ans = 0
    for line in f:
        line = line.strip()
        ranges = line.split(',')
        print(ranges)
        ans = 0
        for r in ranges:
            start, end = map(int, r.split('-'))


            for i in range(start,end+1):
                if is_repeating(i):
                    ans += i


    print(ans)
