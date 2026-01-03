# Basic line-by-line reading
# with open("input/tst_03.txt", "r", encoding="utf-8") as f:
    # ans = 0

    # for line in f:

    #     line = line.strip()
    #     n = len(line)
    #     stack = []
    #     for i in range(n):
    #         elem = line[i]
    #         # stack empty
    #         if not stack:
    #             stack = [elem]
    #         # elem greater than first val of stack
    #         elif elem > stack[0] and i != n-1:
    #             stack = [elem]
    #         # stack only has one elem
    #         elif len(stack) == 1:
    #             stack.append(elem)
    #         # replace last val of stack
    #         else:
    #             stack[-1] = max(elem, stack[-1])

    #     print(stack)
    #     ans += int(''.join(stack))

    # print(ans)

with open("input/in_03.txt", "r", encoding="utf-8") as f:
# with open("input/tst_03.txt", "r", encoding="utf-8") as f:
    ans = 0
    for line in f:
        line = line.strip()

        stack = []
        discard_countdown = len(line) - 12

        for val in line:
            # if we can throw elements off the stack, we throw
            while discard_countdown > 0 and stack and val > stack[-1]:
                stack.pop()
                discard_countdown -= 1

            # stack has room
            if len(stack) < 12:
                stack.append(val)
            else:
                discard_countdown -= 1

        final = int(''.join(stack))
        print(final)
        ans += final

    print(ans)


