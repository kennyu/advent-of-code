from functools import lru_cache

with open("input/in_11.txt", "r", encoding="utf-8") as f:
    mapping = dict()
    for line in f:
        devices = line.strip().split()
        mapping[devices[0].strip(':')] = devices[1:]

    next = mapping['you']
    ans = 0
    while next:
        new_next = []
        for n in next:
            if n == 'out':
                ans += 1
            else:
                for m in mapping[n]:
                    new_next.append(m)

        next = new_next

    print('Part 1:', ans)

    @lru_cache(None)
    def count_paths(u, has_dac, has_fft):
        if u == 'out':
            return 1 if has_dac and has_fft else 0

        total = 0
        for v in mapping.get(u, []):
            total += count_paths(
                v,
                has_dac or u == 'dac',
                has_fft or u == 'fft'
            )
        return total

    ans = 0
    for v in mapping['svr']:
        ans += count_paths(v, v == 'dac', v == 'fft')

    print('Part 2: ', ans)
