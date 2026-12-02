
from aoc import get_input

lines = get_input(day=2).splitlines()


def traverse_path(instruction: list[str]) -> int:
    s = 'roygbvroygbv'
    s_len = len(s)
    col_idx = {s[i]: i for i in range(s_len)}
    j = res = 0

    for c in instruction:
        i = col_idx[c]
        if i > j:
            add = i - j
        else:
            add = s_len - (j - i)
        res += add or s_len
        j = i

    return res

def maximise_path(instruction: list[str]) -> int:
    s = 'rvbgyo'
    s_len = len(s)
    counter = {c: 0 for c in s}
    for c in instruction:
        counter[c] += 1

    j = res = 0

    for i, v in enumerate(iterable=s):
        if counter[v]:
            res += s_len - (i - j)
            res += (counter[v] - 1) * s_len
            j = i

    return res


def test_part_1(cases: list[tuple[str, int]]):
    for instruction, expected in cases:
        actual = traverse_path(instruction=instruction)
        assert actual == expected, f'{instruction}: expected {expected}, got {actual}'


def test_part_2(cases: list[tuple[str, int]]):
    for instruction, expected in cases:
        actual = maximise_path(instruction=instruction)
        assert actual == expected, f'{instruction}: expected {expected}, got {actual}'


if __name__ == '__main__':
    test_part_1(cases=[
        ('vbgyor', 66),
        ('roygbv', 11),
        ('vvvvvv', 71),
        ('obbvb', 34),
    ])
    test_part_2(cases=[
        ('rybryb', 32),
        ('vrvbvg', 33),
        ('groovyyoyo', 55),
        ('roygbvroygbvroygbv', 103),
    ])

    print(traverse_path(instruction=lines[0]))
    print(maximise_path(instruction=lines[0]))
