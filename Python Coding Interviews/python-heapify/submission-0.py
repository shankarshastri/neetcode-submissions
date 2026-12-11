import heapq
from typing import List, Any

def heapify(items: List[Any]) -> List[Any]:
    heap = items.copy()
    heapq.heapify(heap)
    return heap


def heapify_strings(strings: List[str]) -> List[str]:
    return heapify(strings)


def heapify_integers(integers: List[int]) -> List[int]:
    return heapify(integers)


def heap_sort(nums: List[int]) -> List[int]:
    heap = heapify(nums)
    return [heapq.heappop(heap) for _ in range(len(heap))]

# do not modify below this line
print(heapify_strings(["b", "a", "e", "c", "d"]))
print(heapify_integers([3, 4, 5, 1, 2, 6]))
print(heap_sort([3, 4, 5, 1, 2, 6]))
