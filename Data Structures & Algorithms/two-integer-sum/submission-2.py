class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        h_map = {i: index for index, i in enumerate(nums)}

        for index, element in enumerate(nums):
            if element in h_map and (target - element) in h_map:
                if index != h_map[target - element]:
                    return [min(index, h_map[target - element]), max(index, h_map[target - element])]
        return []