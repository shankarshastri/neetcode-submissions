class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_elements = [-1]
        curr_max = -1
        for element in list(reversed(arr)):
            curr_max = max(curr_max, element)
            max_elements.append(curr_max)
        max_elements.reverse()
        return max_elements[1:]