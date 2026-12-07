
from aoc import get_input, timed

lines = get_input(day=4).splitlines()

def compare(s1, s2):
    j = 0
    s1_list = list(s1)

    for i in range(len(s2)):
        j = j % len(s1)

        if s1_list[j] != s2[i] and s2[i] != '?':
            if s1_list[j] != '?':
                return False
            else:
                s1_list[j] = s2[i]
        j += 1

    return True

@timed
def find_min_length(lines: list[str]) -> int:
    res = 0
    
    for l in lines:
        trim_l = l.lstrip('?')

        if not trim_l:
            res += 1
            continue

        new = trim_l + ('?' * (len(l) - len(trim_l)))

        for i in range(len(new)):
            if compare(s1=new[:i + 1], s2=new[i + 1:]):
                res += i + 1
                break

    return res

        
        


def test(cases: list[tuple[list[str], int]]):
    for given, expected in cases:
        actual = find_min_length(lines=given)
        assert actual == expected, f'expected {expected}, got {actual} for input:\n' + '\n'.join(given)


if __name__ == '__main__':
    test(cases=[
        ([
            'rgbrgbrgbr',  # 3
            '?rv',         # 2
            'o??v???y?y',  # 5
            '??bg?v??',    # 4
            '??b?????',    # 1
            '???',         # 1
        ], 3 + 2 + 5 + 4 + 1 + 1),
    ])

    test(cases=[
            ([
                'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'
            ], 16),
        ])

    print(find_min_length(lines))

    print(find_min_length([''.join(lines)]))
