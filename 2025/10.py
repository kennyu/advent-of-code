from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from typing import Dict, List, Sequence, Tuple


BitVec = Tuple[int, ...]
IntVec = Tuple[int, ...]


@dataclass(frozen=True)
class Case:
    target_bits: BitVec                  # from "[..]" where '.'->0 and anything else->1
    candidate_masks: Tuple[BitVec, ...]  # from "(i,j,k)" positions
    target_counts: IntVec                # from "{a,b,c,...}"


def parse_target_bits(token: str) -> BitVec:
    body = token.strip()[1:-1]
    return tuple(0 if ch == "." else 1 for ch in body)


def parse_mask_positions(token: str, n: int) -> BitVec:
    body = token.strip()[1:-1].strip()
    vec = [0] * n
    if body:
        for idx_str in body.split(","):
            idx = int(idx_str.strip())
            vec[idx] = 1
    return tuple(vec)


def parse_counts(token: str) -> IntVec:
    body = token.strip()[1:-1].strip()
    if not body:
        return tuple()
    return tuple(int(x.strip()) for x in body.split(","))


def xor_vec(a: BitVec, b: BitVec) -> BitVec:
    return tuple(x ^ y for x, y in zip(a, b))


def read_cases(path: str) -> List[Case]:
    cases: List[Case] = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            parts = raw.strip().split()
            if not parts:
                continue

            target_token = parts[0]
            counts_token = parts[-1]
            mask_tokens = parts[1:-1]

            target_bits = parse_target_bits(target_token)
            n = len(target_bits)

            candidate_masks = tuple(parse_mask_positions(tok, n) for tok in mask_tokens)
            target_counts = parse_counts(counts_token)

            cases.append(Case(target_bits, candidate_masks, target_counts))
    return cases


def min_masks_to_zero(target: BitVec, masks: Sequence[BitVec]) -> int:
    """
    Minimum subset size of `masks` whose XOR with `target` yields the all-zero vector.
    Returns math.inf if impossible.
    """
    masks_t = tuple(masks)
    INF = 100000000
    @lru_cache(maxsize=None)
    def dp(i: int, curr: BitVec) -> int:
        if not any(curr):
            return 0
        if i >= len(masks_t):
            return INF

        skip = dp(i + 1, curr)  # skip
        take = 1 + dp(i + 1, xor_vec(curr, masks_t[i])) 

        return min(skip, take)

    return dp(0, target)


# --- Part 2 logic ---

Parity = Tuple[int, ...]
PatternCosts = Dict[Parity, Dict[IntVec, int]]

def parity(v: IntVec) -> Parity:
    return tuple(x % 2 for x in v)

def add_vec(a: IntVec, b: IntVec) -> IntVec:
    return tuple(x + y for x, y in zip(a, b))

def build_patterns(coeffs: Sequence[BitVec]) -> PatternCosts:
    # for each subset of coeffs, sum their vectors to get a pattern
    # track the number of presses for each pattern, bucketed by parity

    num_vars = len(coeffs[0])
    
    out: PatternCosts = {p: {} for p in product((0, 1), repeat=num_vars)}

    def helper(i: int, curr: BitVec, cost: int) -> None:
        if i == len(coeffs):
            bucket = out[parity(curr)]
            prev = bucket.get(curr)
            if prev is None or cost < prev:
                bucket[curr] = cost
            return

        helper(i + 1, curr, cost)  # skip
        helper(i + 1, add_vec(curr, coeffs[i]), cost + 1)  # take

    helper(0, (0,) * num_vars, 0)
    return out


def solve_single_part2(coeffs: Sequence[BitVec], goal: IntVec) -> int:

    pattern_costs = build_patterns(coeffs)

    @lru_cache(maxsize=None)
    def aux(g: IntVec) -> int:
        if not any(g):
            return 0
        v = parity(g)
        best = 100000000
        for pattern, pattern_cost in pattern_costs[v].items():
            if all(x <= y for x, y in zip(pattern, g)):
                new_g = tuple((y - x) // 2 for x, y in zip(pattern, g))
                best = min(pattern_cost + 2 * aux(new_g), best)
        return best

    return aux(goal)


def solve_part1(cases: Sequence[Case]) -> int:
    return sum(min_masks_to_zero(c.target_bits, c.candidate_masks) for c in cases)


def solve_part2(cases: Sequence[Case]) -> int:
    return sum(solve_single_part2(c.candidate_masks, c.target_counts) for c in cases)


def main() -> None:
    cases = read_cases("input/in_10.txt")

    part1 = solve_part1(cases)
    print("Part 1:", part1)

    part2 = solve_part2(cases)
    print("Part 2:", part2)


if __name__ == "__main__":
    main()
