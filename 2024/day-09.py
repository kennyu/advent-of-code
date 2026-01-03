if __name__ == "__main__":
    file = 'data/test-09.txt' if False else 'data/day-09.txt'

    with open(file, "r") as f:
        input = f.read()
        input = input.strip()

    def data_str(source):
        count = 0
        ret = []
        for i in range(len(source)):
            if i % 2 == 0:
                for i in range(int(source[i])):
                    ret.append(str(count))
                count += 1
            else:
                for i in range(int(source[i])):
                    ret.append('.')
        return ret

    data = data_str(input)
    #print(data)
    i,j = 0, len(data)-1
    while i < j:
        if data[i] != '.':
            i += 1
            continue
        if data[j] == '.':
            j -= 1
            continue
        data[i], data[j] = data[j], data[i]
        i += 1
        j -= 1

    checksum = 0
    for i in range(len(data)):
        if data[i] != '.':
            checksum += int(data[i])*i

    print(checksum)

    checksum = 0

    def data_str_dense(source):
        count = 0
        ret = []
        for i in range(len(source)):
            if i % 2 == 0:
                ret.append([str(count), int(source[i])])
                count += 1
            else:
                ret.append(['.', int(source[i])])
        return ret

    # using new data structure
    data = data_str_dense(input)

    i = 0
    stack = []
    for i in range(len(data)):
        if data[i][0] != '.':
            stack.append(data[i])

    while stack:
        str_id, count = stack.pop()
        slotted = False
        leftover = 0
        insert_idx = i
        for i in range(len(data)):
            if data[i][0] == '.' and data[i][1] >= count:
                leftover = data[i][1] - count
                data[i] = [str_id, count]
                insert_idx = i+1
                slotted = True
                break
            if data[i] == [str_id, count]:
                break
        if slotted:
            data.insert(insert_idx, ['.',leftover])
            for i in range(len(data)-1,-1,-1):
                if data[i][0] == str_id:
                    data[i][0] = '.'
                    break

    print('processed part b')

    new_checksum = 0
    idx = 0
    for i in range(len(data)):
        if data[i][0] == '.':
            idx += data[i][1]
            continue
        for x in range(data[i][1]):
            new_checksum += int(data[i][0]) * idx
            idx += 1

    print(new_checksum)
