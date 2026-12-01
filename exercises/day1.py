import heapq

from aoc import get_input


lines = get_input(1).splitlines()

def find_three_common_ids(ids: list[str], most_common=True) -> int:
    counter = {}

    for id in ids:
        counter[id] = counter.get(id, 0) + 1

    heap = []

    for k, v in counter.items():
        val = v if most_common else -v
        if len(heap) < 3:
            heapq.heappush(heap, (val, k))
        else:
            if heap[0][0] < val:
                heapq.heappop(heap)
                heapq.heappush(heap, (val, k))

    ans = 1
    for _, id in heap:
        ans *= int(id)
    return ans

most_c = find_three_common_ids(lines, most_common=True)
least_c = find_three_common_ids(lines, most_common=False)

print(most_c, least_c)