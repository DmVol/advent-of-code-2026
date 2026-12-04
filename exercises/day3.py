
from aoc import get_input

lines = get_input(day=3).splitlines()


def find_squares(lines: list[str]) -> int:
    cols = [[] for _ in range(len(lines[0]))]
    res = 0

    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == '#':

                for c in cols[j]:
                    dist = i - c
                    left = j - dist

                    if left >= 0 and lines[c][left] == lines[i][left] == '#':
                        res += 1

                cols[j].append(i)
    return res

def find_rotated_squares(lines: list[str]) -> int:
    points_arr = []
    points_set = set()
    res = 0

    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == '#':
                points_arr.append((i, j))
                points_set.add((i, j))

    for p1 in range(len(points_arr)):
        for p2 in range(p1 + 1, len(points_arr)):

            diff = (points_arr[p2][0] - points_arr[p1][0], points_arr[p2][1] - points_arr[p1][1])
            add = (-diff[1], diff[0])

            p3 = (points_arr[p1][0] + add[0], points_arr[p1][1] + add[1])
            p4 = (points_arr[p2][0] + add[0], points_arr[p2][1] + add[1])

            if p3 in points_set and p4 in points_set:
                res += 1

        
    return res // 2




def test_part_1(cases: list[tuple[list[str], int]]):
    for grid, expected in cases:
        actual = find_squares(lines=grid)
        assert actual == expected, f'expected {expected}, got {actual} for grid:\n' + '\n'.join(grid)


def test_part_2(cases: list[tuple[list[str], int]]):
    for grid, expected in cases:
        actual = find_rotated_squares(lines=grid)
        assert actual == expected, f'expected {expected}, got {actual} for grid:\n' + '\n'.join(grid)


if __name__ == '__main__':
    test_part_1(cases=[
        ([
            '#..#',
            '.##.',
            '.##.',
            '#..#',
        ], 2),
        ([
            '#...#..',
            '.......',
            '..#...#',
            '.......',
            '#...#..',
            '.......',
            '..#...#',
        ], 2),
        ([
            '#.#.#',
            '.....',
            '#.#.#',
            '.....',
            '#.#.#',
        ], 5),
        ([
            '#####',
            '#####',
            '#####',
            '#####',
            '#####',
        ], 30),
    ])
    test_part_2(cases=[
        ([
            '#...#',
            '.....',
            '.....',
            '.....',
            '#...#',
        ], 1),
        ([
            '.#...',
            '....#',
            '.....',
            '#....',
            '...#.',
        ], 1),
        ([
            '..#..',
            '.....',
            '#...#',
            '.....',
            '..#..',
        ], 1),
        ([
            '....#..',
            '.......',
            '#......',
            '.......',
            '......#',
            '.......',
            '..#....',
        ], 1),
        ([
            '#..#..#',
            '.......',
            '.......',
            '#..#..#',
            '.......',
            '.......',
            '#..#..#',
        ], 6),
        ([
            '..#....',
            '....#..',
            '.#....#',
            '...#...',
            '#....#.',
            '..#....',
            '....#..',
        ], 6),
        ([
            '#.###',
            '.##.#',
            '##.##',
            '.#.#.',
            '.##.#',
        ], 5),
        ([
            '#######',
            '#######',
            '#######',
            '#######',
            '#######',
            '#######',
            '#######',
        ], 196),
    ])
    

