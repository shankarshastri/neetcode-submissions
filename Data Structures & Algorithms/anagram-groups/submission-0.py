class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counter_map = {}
    
        for element in strs:
            sorted_element = "".join(sorted(element))
            counter_map.setdefault(sorted_element, []).append(element)
        return list(counter_map.values())
             
        
        