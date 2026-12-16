from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        zero_key = [0] * 26

        seen = defaultdict(list)

        for st in strs:
            key = zero_key.copy()
            for char in st:
                key[ord(char)-ord("a")] += 1
            key = tuple(key)
            seen[key].append(st)
        
        return list(seen.values())