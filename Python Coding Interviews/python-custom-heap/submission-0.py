import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    results = []
    updated_nums = [(-num, num) for num in nums]
    heapq.heapify(updated_nums)
    while updated_nums:
        results.append(heapq.heappop(updated_nums)[1])
    return results



# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
