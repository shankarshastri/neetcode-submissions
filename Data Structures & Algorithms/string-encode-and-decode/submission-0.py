class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for element in strs:
            encoded_str = encoded_str + str(len(element)) + "#" + element
        return encoded_str


    def decode(self, s: str) -> List[str]:
        results = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j = j + 1
            results.append(s[j + 1 : j + 1 + int(s[i : j])])                
            i = j + 1 + int(s[i : j])
        return results
            
